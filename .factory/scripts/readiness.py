"""Rebuild PR delivery summaries from trusted supervisor records. No network access."""
import argparse
import hashlib
import json
from pathlib import Path

from reconcile import reconcile


def read(path):
    return json.loads(path.read_bytes())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def duplicate(root, state, test):
    fields = ("repository_id", "source_run", "attempt", "reporter_run")
    ids = [state["repository_id"], test["source_run"], test["attempt"], test["reporter_run"]]
    require(all(type(n) is int and n > 0 for n in ids), "Invalid source identity")
    repo, run, attempt, reporter = ids
    ordinary = state["verification"]["ordinary_completion"]["preflights"]
    sources = [p for p in ordinary if (p["run"], p["attempt"]) == (run, attempt)]
    require(len(sources) == 1 and sources[0]["conclusion"] == "success", "Missing successful preflight")
    source = sources[0]
    require(source["reporter"] != reporter and test["kind"] == "duplicate_test", "Wrong reporter")
    path = root / "verdicts" / f"{repo}-{run}-{attempt}.json"
    raw = path.read_bytes()
    blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    require(test["verdict_blob"] == blob, "Original verdict changed")
    expected = dict(zip(fields, ids))
    body = "FACTORY_RECEIPT_V1\n" + "".join(f"{k}={v}\n" for k, v in expected.items()) + "kind=duplicate_test"
    entries = test["deliveries"]
    require(len(entries) == 2, "Expected two receipts")
    comments = [entry["comment_id"] for entry in entries]
    require(all(type(c) is int and c > 0 for c in comments) and
            len(set(comments + [source["comment"]])) == 3, "Repeated or ordinary comment")
    seen = {read(path)["webhook_delivery_id"]}
    for index, entry in enumerate(entries):
        comment = entry["comment_id"]
        delivery = read(root / "deliveries" / f"{comment}.json")
        require(all(delivery[k] == v for k, v in expected.items()) and
                delivery["comment_id"] == comment and delivery["kind"] == "duplicate_test" and
                delivery["receipt_body"] == body and delivery["verdict_blob"] == blob and
                delivery["verdict_path"] == source["verdict_path"], "Receipt or verdict mismatch")
        uid = delivery["webhook_delivery_id"]
        require(isinstance(uid, str) and uid.strip() and uid not in seen and
                entry.get("webhook_delivery_id") in (None, uid), "Invalid delivery identity")
        seen.add(uid)
        counts = delivery["duplicate_evidence"] if index else delivery
        for key in ("additional_repair_runs", "additional_repair_attempts",
                    "additional_worker_starts", "additional_deployments"):
            require(counts[key] == 0, f"Unexpected {key}")
        require(delivery["worker_dispatches_by_supervisor"] == delivery["deployments_by_supervisor"] == 0,
                "Unexpected supervisor action")
        if index:
            require(counts["verdict_count"] == 1 and counts["comment_ids"] == comments and
                    counts["webhook_delivery_ids"] == [entries[0]["webhook_delivery_id"], uid],
                    "Duplicate evidence mismatch")
        entry["webhook_delivery_id"] = uid
    test.update(identical_body=True, verdict_count=1, worker_starts=0, deployments=0,
                additional_repair_runs=0, additional_repair_attempts=0)
    test.pop("outstanding", None)


def evaluate(root):
    install = read(root / "installation.json")
    state = read(root / "supervisor.json")
    require(install["repository_id"] == state["repository_id"], "Repository mismatch")
    checks = install["checks"]
    errors = (OSError, ValueError, KeyError, TypeError, IndexError, AttributeError)
    try:
        state = reconcile(root)
        ordinary = "pass"
    except errors:
        ordinary = "blocked"
    verification = state["verification"]
    verification["ordinary_completion"]["status"] = ordinary.upper()
    checks["ordinary_delivery"].update(status=ordinary, detail=(
        "Ordinary preflights match source verdicts." if ordinary == "pass"
        else "Missing or inconsistent preflight evidence."))
    key = "duplicate_test" if "duplicate_test" in verification else "rc3_duplicate_test"
    if key in verification:
        test = verification[key]
        try:
            require(ordinary == "pass", "Ordinary delivery blocked")
            duplicate(root, state, test)
            status, detail = "pass", "Two distinct deliveries reused one unchanged verdict without extra work."
        except errors as error:
            status, detail = "blocked", f"Check receipt evidence: {error}"
        test["status"] = status.upper()
        if status == "blocked":
            test["outstanding"] = detail
        checks["duplicate_delivery"].update(status=status, detail=detail)
    elif checks["duplicate_delivery"]["status"] == "pass":
        checks["duplicate_delivery"].update(status="blocked", detail="Missing duplicate test identity.")
    return {"installation.json": install, "supervisor.json": state}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    records = evaluate(args.root)
    if args.write:
        for name, record in records.items():
            path = args.root / name
            if read(path) != record:
                path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: v["status"] for k, v in records["installation.json"]["checks"].items()}))

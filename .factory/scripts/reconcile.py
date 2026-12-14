"""Print reconciled supervisor JSON from recorded ordinary preflights. Read only."""
import json
import sys
from pathlib import Path


def reconcile(root):
    state = json.loads((root / "supervisor.json").read_text())
    ordinary = state["verification"]["ordinary_completion"]
    runs = ordinary["preflights"]
    if not runs:
        raise ValueError("No scheduled preflights")
    for run in runs:
        key = f"{state['repository_id']}-{run['run']}-{run['attempt']}"
        path = root / "verdicts" / f"{key}.json"
        verdict = json.loads(path.read_text())
        expected = {
            "repository_id": state["repository_id"],
            "source_run": run["run"],
            "attempt": run["attempt"],
            "source_workflow": state["source_workflow"],
            "reporter_run": run["reporter"],
            "comment_id": run["comment"],
            "worker_starts": 0,
            "deployments": 0,
        }
        jobs = {job["name"]: job["conclusion"] for job in verdict["jobs"]}
        if run["conclusion"] not in ("success", "failure"):
            raise ValueError(f"Unexpected conclusion for {key}")
        expected_jobs = dict.fromkeys(["claim", "repair", "verify", "stage"], "skipped")
        expected_jobs["baseline"] = run["conclusion"]
        if (any(verdict.get(k) != v for k, v in expected.items())
                or not verdict.get("webhook_delivery_id")
                or len(verdict["jobs"]) != 5 or jobs != expected_jobs):
            raise ValueError(f"Evidence mismatch for {key}")
        run["verdict_path"] = ".factory/verdicts/" + path.name
    ordinary["status"] = "PASS"
    return state


if __name__ == "__main__":
    print(json.dumps(reconcile(Path(sys.argv[1])), indent=2))

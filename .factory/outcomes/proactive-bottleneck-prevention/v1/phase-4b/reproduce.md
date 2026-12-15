# Reproduce the Phase 4B synthetic experiment

The analysis uses Node 24.24.0, Python 3.12.16, NumPy 2.3.5, scikit-learn 1.8.0, SciPy 1.17.0 and pandas 2.2.3. Use a fresh disposable directory containing the five analysis scripts here and a byte-exact copy of [hospital-sim.ts](https://github.com/chazillas/srs-ai-navigator/blob/bcb2f8938722ad41ab681f1c43360ab1830693c1/src/lib/hospital-sim.ts). The generator verifies its Git blob. No API key, model service, product build or deployment is involved.

1. Run the following commands locally, in order. The two training shards and two blind shards can be generated concurrently. Training includes simulated outcomes. Blind exports include only check-time predictors and row identifiers. The generator wraps the pinned batch simulator in memory to vary the seed, expose its trace and apply the stated sensitivities. The underlying simulator computes full schedules even in blind mode. Only projected snapshots pass to the model.

```sh
node generate.mjs train 1 2000
node generate.mjs train 2001 4000
node generate.mjs blind 4001 5000
node generate.mjs blind 5001 6000
python3 choose.py
```

2. Compare lock.json with the [archived lock](https://github.com/chazillas/factory-first-install/blob/8469166d82db30c2090aaa513328d2e93608dcd5/.factory/evidence/recovery-4b-20261215-01/lock.json). The recommendation table was committed before the two reveal commands. Verify the training and decision files against the archive before evaluating. Keep local runs outside the product repository. The original run used the first five training seeds for a script smoke check, overwriting that partial shard with the complete training shard before fitting. No held-out examples were used to alter the design.

```sh
node generate.mjs reveal 4001 5000
node generate.mjs reveal 5001 6000
python3 replay.py
python3 summarize.py
node audit.mjs
```

3. Compare the case rows, metrics and printed audit with the [evidence folder](https://github.com/chazillas/factory-first-install/tree/8675e2d7bdb5baefa83bb9eca4111d2974339460/.factory/evidence/recovery-4b-20261215-01). The compressed decision inputs concatenate blind4001.ndjson then blind5001.ndjson. Full patient traces are regenerated from the pinned source. Times in the CSV are hours from simulation origin. Join by seed, variant and hour. The audit selects two examples after scoring and checks the two AI proposals against baseline traces.

## Column guide

- In locked.csv, variant base is the primary test, late closes the downstream service at 20:00, p6 changes only recovery priority. Risk is the forecast of at least two waiting at +60 minutes. Gain is predicted combined patient-hours saved. Win and harm estimate strict gain and displacement, respectively. Suffixes 1 and 2 identify the first and second due arrivals. Rule, positive and ai encode the simple rule, AI without abstention and full AI. Values 1 and 2 are proposed targets, 0 keeps the plan and −1 requests verification with no simulated change. Rationale and pressure are deterministic explanations based on model thresholds and observable demand. The simulator has no staff reply process.
- In outcomes.csv, waiting is the realized queue at +60. Gain is realized combined hours saved. Downstream is additional hours of waiting at the next service, positive for more. Urgent counts episodes with increased waiting at either stage. Urgent_hours sums increases, without offsetting improvements. Care_later, downstream_later and later count affected starts, longer subsequent waits and later completions. Moved distinguishes a change from a proposal that does nothing. Strict is the frozen binary endpoint. Outcomes are calculated for all options, including those never selected. Replay uses the original start order to resolve conflicts. Capacity checks use half-open intervals.
- The summary joins forecasts and outcomes with explicit column suffixes. An initial ambiguous-column error in the summary stopped that join. Only the column names were disambiguated. No predictions or outcomes changed. The JavaScript audit recomputes policy counts and totals directly from both CSVs. The Python replay independently checks original schedules and computes held-out effects, while the JavaScript generator uses a separate counterfactual implementation for training. Both implementations and the audit were authored by the same assistant. This is computational separation, not external clinical review.

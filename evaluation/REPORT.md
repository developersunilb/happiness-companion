# Benchmark status report, version 2.1, 15 December 2026

**Execution is blocked, so no model has been run. There are no accuracy, latency or memory results.**

**Obstacle:** this workspace cannot reach the model registry. `registry.ollama.ai` returns HTTP 403 from the
network allowlist (retried 15 December 2026), and Ollama is not installed here. Nothing was tried through
mirrors or other hosts. Nothing was made up.

**To run it on the Windows computer:** install Python and Ollama, unzip, double-click `evaluation\run_benchmark.bat`
(or run `ollama pull qwen3:0.6b`, `ollama pull qwen3.5:0.8b`, `ollama pull qwen3.5:2b`, then `cd evaluation`,
`python -m unittest`, `python check_dataset.py`, `python run_eval.py`). It runs all three models with all three approaches
on the dev and validation splits and writes `report.md`, `results.json` and `safety_review.csv` under `results\`.

| Item | Status |
| --- | --- |
| Dataset: 304 cases (160 dev, 69 validation, 75 held-out) plus 54 human-review conversations | Done, awaiting your review |
| Trajectory, self-correction, stale and silence cases | Done (31 added) |
| Encouragement criteria in the runner | Done; 13 code tests pass |
| Overlap check across splits | PASS, highest 0.72 (text similarity only) |
| Runner end to end | Checked with a stand-in model only, which says nothing about real models |
| Simulated timing rules | 7 code tests pass |
| Real-audio timing | NOT DONE, planned in `REAL_TIME_TESTING.md` |
| Online architecture | Proposed in `docs/ONLINE_ARCHITECTURE.md`; not approved; no provider chosen |
| Results for three models and three approaches | NOT VERIFIED |
| Independent human review | NOT DONE (set and guide ready) |
| Safety review | NOT DONE |

## Recommendation
**Do not proceed to Android MVP development.** The intelligence is not yet shown to work. Next: run the benchmark on
the Windows computer, send the `results` folders, have people complete the human review, then decide. If a small model
passes, Phase 1 online may be skipped entirely.

## Limits that remain
- AI-written cases and prompts; the human review set is the independent check.
- Small safety sets: 0 errors in n cases still allows about 3/n (for the 19 held-out and human-review safety cases about 16%).
- No speech recognition, accent, audio timing, phone speed or battery results.
- Tone cannot be scored automatically.

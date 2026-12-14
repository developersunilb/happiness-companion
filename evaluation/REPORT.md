# Benchmark status report, 15 December 2026

**No model has been run. There are no accuracy, latency or memory results.** The workspace where this
was built is not allowed to reach the model registry (`registry.ollama.ai`, HTTP 403).

| Item | Status |
| --- | --- |
| Dataset with IDs, explanations, difficulty, three splits | Done, awaiting your review |
| Overlap check across splits | PASS (text similarity only) |
| Runner, metrics, report and safety sheet | Code checked with a stand-in model |
| Timing and repetition rules | 7 code tests pass; not tried with people |
| Results for the three models | NOT VERIFIED |
| False-interruption and safety analysis | NOT VERIFIED (written by the runner) |
| Latency and memory | NOT VERIFIED (measured by the runner, on the PC) |
| Human safety review | NOT DONE |

## The eight questions

1. Best model: unknown.
2. Most reliable approach: unknown.
3. Meets the criteria: not demonstrated.
4. Unnecessary interruptions: unknown.
5. Distress versus ordinary frustration: unknown.
6. Suitable for S25 Ultra testing: undecided.
7. Remaining risks: small models may miss sarcasm and hidden distress; cases are AI-written and not
   independent; speech errors and accents are untested; small test sets cannot prove zero safety errors
   (0 errors in n cases still allows roughly 3/n: about 23% for the 13 held-out safety cases, about 8%
   for all 38).
8. Proceed to the Android MVP: **No.** Run the benchmark and review it first.

`results/<time>-<split>/report.md` answers these questions from real runs, and `results.json` holds
every model output.

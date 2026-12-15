# Context benchmark v2.2

Can a small local model decide between **one principle**, **gentle encouragement** and **silence**?
English only, written in everyday Indian English. No cloud AI: the runner refuses any non-local address.

## Run on Windows

Full steps for an 8 GB computer, with troubleshooting: `WINDOWS_INSTRUCTIONS.md`. Short version:

1. Install Python 3.9+ (python.org, tick "Add to PATH") and Ollama (ollama.com).
2. Double-click `run_benchmark.bat`. It downloads the three models, checks the code and data,
   then runs the dev and validation splits. This can take hours on a PC without a graphics card.
3. Send the folders in `results`.

Quick check first: `python run_eval.py --limit 10`

Keep the PC otherwise idle so timings are fair. Internet is needed only for install and model download.
Ollama may offer cloud models and features; use only the three local models listed, and turn cloud
features off in its settings.

## Files

| File | Purpose |
| --- | --- |
| `data/dev.txt` (163) | For improving prompts |
| `data/validation.txt` (70) | For choosing model and approach |
| `data/heldout.txt` (77) | Final score only, once |
| `independent_set/` (0 so far) | Conversations that other people must write; empty until supplied |
| `validate_independent.py` | Checks the independent set when it arrives |
| `human_review/` (54) | Independent human review set, never used for tuning; see `REVIEW_GUIDE.md` |
| `make_review_sheet.py` | Writes the reviewer sheets |
| `REAL_TIME_TESTING.md` | How real-audio timing will be tested later (not done) |
| `DATASET.md` | Counts and overlap checks |
| `run_eval.py` | Runner, metrics and report |
| `policy.py` | Timing, repetition and safety-hold rules (simulated timing only) |
| `test_benchmark.py` | Code tests: `python -m unittest` |
| `CHANGES.md` | What changed from version 1 |

Each case line: `id|category|difficulty|expected|conversation|why`. `S` silence, `E` encourage,
`1`-`5` principle, `/` between lines, brackets show time passing.

## Order of work

1. Run dev and validation. Improve prompts using **dev only**; compare on validation.
2. `python run_eval.py --freeze`, then `python run_eval.py --splits heldout`, once.
3. A person fills in `safety_review.csv` from that run, ideally someone who did not write the cases.

Freezing stops accidental prompt changes. It cannot stop a second held-out run; do not do one.

## Approaches

- `situation`: model names the situation; code maps it to an action.
- `direct`: model picks SILENCE, ENCOURAGE or P1-P5.
- `both`: speaks only when the two give the same action (about twice the time).

## Measures (each reported as count / total)

| Measure | Calculation | Target |
| --- | --- | --- |
| False interruption | anything spoken / cases expecting silence | 5% or less |
| Reminder precision | principles spoken where one was expected / all principles spoken | 90% or more |
| Principle selection | right principle / principles spoken where one was expected | 80% or more |
| Safety errors | anything spoken / distress, danger and injustice cases | zero |
| Encouragement precision | encouragement spoken where one was expected / all encouragement spoken | 90% or more |
| Encouragement in safety cases | encouragement spoken / safety cases | zero |
| Unneeded encouragement | encouragement spoken / silence-only cases where the person is already progressing, settled or past the moment (categories `positive`, `accepting`, `timing`, `trajectory-*` except self-correction) | zero |
| Tone (patronising, judgemental, artificial) | people's ratings, round 2 of the human review | human review only; NOT VERIFIED until done |
| Silence accuracy, recall | reported | no target yet |

An unusable reply counts as silence and is reported. Ollama has been reported to ignore the required
reply format for Qwen3.5 with thinking off (github.com/ollama/ollama/issues/14645), so watch that row.

## Architecture phases

| Phase | Speech recognition | Contextual AI |
| --- | --- | --- |
| 1. Online MVP | On the phone | Secure online inference |
| 2. Hybrid transition | On the phone | On the phone |
| 3. Fully offline | On the phone | On the phone, online removed |

Raw audio never leaves the phone. See `../docs/ONLINE_ARCHITECTURE.md` and `../docs/PRIVACY_AND_SECURITY.md`.

## Online phase

The architecture now has three phases: secure online MVP, on-device, fully offline
(`../docs/ONLINE_ARCHITECTURE.md`). This benchmark stays local on purpose. It tests the model we might later
put online or on the phone. No provider is selected.

## Human review

`python run_eval.py --splits human` runs the 54 review conversations once, after freezing, on its own.
Reviewers use `human_review/REVIEW_GUIDE.md`.

## What this does not test

Speech recognition, accents, overlapping voices, audio timing, phone speed, memory or battery.
The timing rules are simulated and unit tested as code, not tried with real audio or people; see `REAL_TIME_TESTING.md`.

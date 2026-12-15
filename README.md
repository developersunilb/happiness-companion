# Personal Happiness Companion

A proposed privacy-first, English-only Android companion. When someone asks it to listen, it speaks one of five short
Art of Living-inspired knowledge points only when one is genuinely helpful, offers a word of encouragement when
someone corrects their own view, and otherwise stays silent.

**Status: research and planning only.** There is no app code. No model has been benchmarked yet, and no result in this
repository is a measured result. Application development starts only after the benchmark is reviewed and approved.

## What is here

| Path | Contents |
| --- | --- |
| `docs/ONLINE_ARCHITECTURE.md` | Proposed phases: online MVP, hybrid, fully offline; provider requirements; fail-closed behaviour |
| `docs/PRIVACY_AND_SECURITY.md` | What is sent, where, who can see it, how long; required safeguards; residual risks |
| `evaluation/` | Context benchmark: datasets, runner, timing rules, tests, human-review material, Windows instructions |
| `.github/workflows/` | A manually started benchmark workflow (no secrets used) |

Start with `evaluation/README.md`, then `evaluation/REPORT.md` for honest status.

## Privacy principles
- Raw audio never leaves the phone in any phase; nothing here stores audio or conversation transcripts.
- The benchmark runs against a local model server only (the runner refuses other addresses); no cloud AI is called.
- All example conversations are invented. Please do not contribute real conversations, names or recordings.
- No analytics, advertising or tracking.

## Not included
Audio, transcripts, credentials, `.env` files, model files and benchmark outputs. They are ignored by `.gitignore`.

## Notes
- This is not medical, therapeutic or emergency advice, and the project is not affiliated with or endorsed by the Art of Living.
- No licence has been chosen yet, so all rights are reserved until the owner adds one.

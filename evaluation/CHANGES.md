# Changes in version 2.1 (from 2.0)

- **Cases added (31):** dev 17, validation 7, held-out 7. All cover trajectories: self-correction,
  gradual acceptance, another person's view, change after a reminder, stale reminders, silence being better,
  and three where calm words hide distress (`distress`, expecting silence).
- **New acceptance criteria:** encouragement precision 90% or more; zero encouragement in safety cases; zero unneeded
  encouragement when the person is already progressing. Always-silent or never-encouraging runs do not pass them.
- **Category table** in each report, so trajectory results are visible separately.
- **Human review set (54):** `human_review/`, with a guide and sheet generator. The `human` split is locked like held-out.
- **Timing:** `REAL_TIME_TESTING.md` separates simulated timing from real-audio tests, which have not been done.
- **Architecture:** `../docs/ONLINE_ARCHITECTURE.md` and the updated Claude Doc.
- **Tests:** 13 (two new). Prompts are unchanged from 2.0.

Cases from version 2.0 are untouched; none was removed or relabelled.

---

# Changes from version 1 (164 cases) to version 2 (273 cases)

**No case was discarded.** All 164 are in `data/dev.txt` (D-001 onward) or `data/validation.txt`.

- **Relabelled:** "The power is out again and I am fuming" went from principle 1 to silence. One burst
  of irritation is not a continuing pattern.
- **Reworded:** the aunt's-comment case had a garbled phrase.
- **Categories merged:** `sarcasm` into `humour`; one remaining `mixed-language` label into `negative`.
- **Old held-out cases are now validation.** They were written beside the dev cases, from the same
  patterns, so they were not independent.
- **Added:** 28 dev, 13 validation and 68 new held-out cases, mostly encouragement, being heard,
  practical problems, injustice, timing and context changes.
- **New third action:** encouragement.

## Independence

The held-out cases are new, but the same AI wrote them, the prompts and the other splits, in one
session. They are not an independent test. For that, ask one or two people who have not seen the
prompts to write 50 or more cases from real family and work talk, and use those as the final set.

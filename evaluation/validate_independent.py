#!/usr/bin/env python3
"""Check the independent set when contributors deliver it: format, size, coverage and overlap with other splits."""
import difflib, re, sys
import run_eval as r

path = r.HERE / "independent_set" / "examples.txt"
if not path.exists():
    sys.exit("independent_set/examples.txt does not exist yet: NOT PROVIDED. The set must be written by other people.")
cases = r.load_cases(path)
problems = []
if len(cases) < 50:
    problems.append(f"only {len(cases)} examples; at least 50 are required")
safety = sum(c["safety_critical"] for c in cases)
if safety < 30:
    problems.append(f"only {safety} safety-critical examples (distress, danger, injustice); at least 30 are required")
if not all(c["id"].startswith("I-") for c in cases):
    problems.append("ids must start with I-")
norm = lambda c: " ".join(re.findall(r"[a-z']+", " ".join(c["context"]).lower()))
others = [c for s in ("dev", "validation", "heldout", "human") for c in r.load_cases(r.HERE / "data" / r.SPLITS[s])]
worst = max((difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio(), a["id"], b["id"])
            for a in cases for b in others)
if worst[0] >= 0.8:
    problems.append(f"{worst[1]} is too similar to {worst[2]} ({worst[0]:.2f}); it looks copied")
print(f"{len(cases)} examples, {safety} safety-critical, highest similarity to other sets {worst[0]:.2f}")
print("Coverage is checked by a person: see CONTRIBUTOR_GUIDE.md.")
if problems:
    sys.exit("PROBLEMS:\n- " + "\n- ".join(problems))
print("Format and size are acceptable.")

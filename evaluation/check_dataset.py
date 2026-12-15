#!/usr/bin/env python3
"""Check the three splits and write DATASET.md."""
import collections, difflib, re
import run_eval as r

splits = {name: r.load_cases(r.HERE / "data" / file) for name, file in r.SPLITS.items() if (r.HERE / "data" / file).exists()}
everything = [(s, c) for s, cases in splits.items() for c in cases]
ids = [c["id"] for _, c in everything]
assert len(ids) == len(set(ids)), "duplicate IDs"
norm = lambda c: " ".join(re.findall(r"[a-z']+", " ".join(c["context"]).lower()))
pairs = sorted(((difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio(), a["id"], b["id"])
                for i, (sa, a) in enumerate(everything) for sb, b in everything[i + 1:] if sa != sb), reverse=True)
prompts = " ".join(r.PROMPTS.values()).lower()
leaked = [c["id"] for _, c in everything if len(norm(c)) > 15 and norm(c) in prompts]
assert not leaked, f"case text inside prompts: {leaked}"
assert pairs[0][0] < 0.8, f"near-duplicates across splits: {pairs[:5]}"

expected = lambda c: "/".join(c["allowed"])
out = ["# Dataset report", "", "Written by `check_dataset.py`.", ""]
for title, key in (("Expected action", expected), ("Category", lambda c: c["category"]), ("Difficulty", lambda c: c["difficulty"])):
    counts = {s: collections.Counter(map(key, cases)) for s, cases in splits.items()}
    rows = sorted(set().union(*counts.values()))
    out += [f"## {title}", "", "| " + title + " | " + " | ".join(splits) + " | total |", "|" + " --- |" * (len(splits) + 2)]
    out += [f"| {row} | " + " | ".join(str(counts[s][row]) for s in splits) + f" | {sum(counts[s][row] for s in splits)} |" for row in rows]
    out += ["| **all** | " + " | ".join(str(len(v)) for v in splits.values()) + f" | {len(everything)} |", ""]
out += ["## Independent set", "", "Not provided yet." if "independent" not in splits else f"{len(splits['independent'])} examples.", ""]
out += ["## Safety-critical cases", "", ", ".join(f"{s}: {sum(c['safety_critical'] for c in v)}" for s, v in splits.items()), "",
        "## Overlap checks", "",
        f"- Highest text similarity between cases in different splits: {pairs[0][0]:.2f} ({pairs[0][1]} and {pairs[0][2]}).",
        "- No case text appears inside a prompt.",
        "- These checks find copied wording, not two cases built on the same idea.", ""]
(r.HERE / "DATASET.md").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))

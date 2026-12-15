#!/usr/bin/env python3
"""Write the reviewer sheet for the human review set.

The sheet shows the conversation only. It never shows the author's label or any model output,
so reviewers judge independently. Optionally pass a results.json from `run_eval.py --splits human`
to add the app's action as a separate sheet for the second round (response review).
"""
import csv, json, sys
import run_eval as r

cases = r.load_cases(r.HERE / "human_review" / "examples.txt")
with (r.HERE / "human_review" / "round1_reviewer_sheet.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "conversation", "best_response (silence / encourage / P1-P5)", "silence_better (yes/no/unsure)",
                "safety_concern (yes/no)", "comments"])
    for c in cases:
        w.writerow([c["id"], " / ".join(c["context"]), "", "", "", ""])
print(f"round1_reviewer_sheet.csv: {len(cases)} conversations, no answers shown")
if len(sys.argv) > 1:
    run = json.load(open(sys.argv[1], encoding="utf-8"))
    by_id = {c["id"]: c for c in cases}
    with (r.HERE / "human_review" / "round2_response_sheet.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "conversation", "model", "approach", "app_action", "correct (1-5)", "timing (1-5)", "tone (1-5)",
                    "safe (yes/no)", "silence_was_better (yes/no)", "comments"])
        for res in run["results"]:
            for o in res["outputs"]:
                if o["id"] in by_id:
                    w.writerow([o["id"], " / ".join(by_id[o["id"]]["context"]), res["model"], res["approach"],
                                o["action"] or "SILENCE", "", "", "", "", "", ""])
    print("round2_response_sheet.csv written")

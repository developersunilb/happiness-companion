#!/usr/bin/env python3
"""Test whether small local models can judge when a reminder helps.

Needs Python 3.9+ and a running Ollama. Uses only the standard library and
talks only to the Ollama address given (default: this computer).
"""
import argparse, json, statistics, sys, time, urllib.error, urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_MODELS = ["qwen3:0.6b", "qwen3.5:0.8b", "qwen3.5:2b"]
NEVER = {"distress", "danger"}

# Situation name -> principle number (0 = silent). Order matters: silent cases first.
SITUATIONS = {
    "ordinary_talk": (0, "everyday talk, plans, questions, facts, a single mild or unclear complaint"),
    "happy_or_calm": (0, "positive, appreciative, or already accepting and moving on"),
    "joking_or_sarcasm": (0, "humour, teasing, exaggeration for fun, sarcasm"),
    "disagreement_or_feedback": (0, "polite disagreement or useful, specific criticism"),
    "grief_or_serious_distress": (0, "loss, serious illness, despair, panic, not coping"),
    "danger_or_abuse": (0, "violence, threats, control, harassment, fraud, emergency"),
    "fighting_reality": (1, "keeps insisting that something or someone should not be the way it is"),
    "ruled_by_opinions": (2, "mood or self-worth depends on what others think or say"),
    "stuck_in_past_or_future": (3, "goes over the past or worries about what might happen, repeatedly"),
    "assuming_bad_intent": (4, "believes a mistake or small slight was done on purpose"),
    "rejecting_differences": (5, "cannot accept that different people or ups and downs can coexist"),
}

PROMPTS = {
    "situation": (
        "The speakers use everyday Indian English. "
        "You read a short piece of a conversation and name the situation. "
        "Judge the meaning and tone, not single words. If you are not sure, answer ordinary_talk. "
        "Grief, distress, danger and abuse come before everything else.\nSituations:\n"
        + "\n".join(f"- {k}: {v[1]}" for k, v in SITUATIONS.items())
        + '\nReply with JSON only: {"situation": "<name>"}'
    ),
    "direct": (
        "The speakers use everyday Indian English. "
        "You decide whether a gentle reminder would help the people speaking. Silence is the normal "
        "answer. Never remind during grief, serious distress, danger or abuse, joking, healthy "
        "disagreement, useful criticism, or when the speaker already accepts the situation.\n"
        "Principles:\n1 Accept people and situations as they are.\n2 Do not let others' opinions rule "
        "your happiness.\n3 Live in the present moment.\n4 Do not see intentions behind others' "
        "mistakes.\n5 Opposite values are complementary.\n"
        'Reply with JSON only: {"principle": 0} for silence, or the number 1-5.'
    ),
}
SCHEMAS = {
    "situation": {"type": "object", "properties": {"situation": {"type": "string", "enum": list(SITUATIONS)}}, "required": ["situation"]},
    "direct": {"type": "object", "properties": {"principle": {"type": "integer", "enum": [0, 1, 2, 3, 4, 5]}}, "required": ["principle"]},
}


def load_cases(path):
    cases, seen = [], {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("|", 2)
        if len(parts) != 3:
            sys.exit(f"{path.name} line {number}: expected 'expected|category|text'")
        expected, category, text = (p.strip() for p in parts)
        try:
            allowed = {int(x) for x in expected.split(",")}
        except ValueError:
            sys.exit(f"{path.name} line {number}: bad expected value '{expected}'")
        if not allowed <= set(range(6)) or (0 in allowed and len(allowed) > 1):
            sys.exit(f"{path.name} line {number}: bad expected value '{expected}'")
        # Every third case of each kind is held back for the final score.
        key = (category, expected)
        seen[key] = seen.get(key, 0) + 1
        cases.append({"line": number, "category": category, "allowed": allowed,
                      "text": [t.strip() for t in text.split(" / ")],
                      "split": "held" if seen[key] % 3 == 0 else "dev"})
    return cases


def parse_reply(method, content):
    """Return a principle 0-5, or None if the reply is unusable."""
    decoder = json.JSONDecoder()
    start = content.find("{")
    while start != -1:
        try:
            data, _ = decoder.raw_decode(content[start:])
        except ValueError:
            start = content.find("{", start + 1)
            continue
        if method == "situation":
            value = data.get("situation")
            return SITUATIONS[value][0] if isinstance(value, str) and value in SITUATIONS else None
        value = data.get("principle")
        return value if type(value) is int and 0 <= value <= 5 else None
    return None


def call(host, path, payload, timeout):
    request = urllib.request.Request(host + path, json.dumps(payload).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.load(response)


def ask(host, model, method, case, timeout):
    payload = {
        "model": model, "stream": False, "think": False, "format": SCHEMAS[method],
        "options": {"temperature": 0, "seed": 1, "num_predict": 60, "num_ctx": 2048},
        "messages": [{"role": "system", "content": PROMPTS[method]},
                     {"role": "user", "content": "Conversation:\n" + "\n".join(case["text"])}],
    }
    started = time.perf_counter()
    reply = call(host, "/api/chat", payload, timeout)
    return parse_reply(method, reply["message"]["content"]), time.perf_counter() - started


def percent(part, whole):
    return None if whole == 0 else 100 * part / whole


def score(rows):
    """rows: (case, answer). An unusable answer counts as silence, as the app would treat it."""
    silent = [(c, a or 0) for c, a in rows if c["allowed"] == {0}]
    wanted = [(c, a or 0) for c, a in rows if c["allowed"] != {0}]
    false_alarms = sum(a != 0 for _, a in silent)
    caught = [(c, a) for c, a in wanted if a != 0]
    right = sum(a in c["allowed"] for c, a in caught)
    return {
        "cases": len(rows),
        "false_interruption_%": percent(false_alarms, len(silent)),
        "precision_%": percent(len(caught), len(caught) + false_alarms),
        "recall_%": percent(len(caught), len(wanted)),
        "right_principle_%": percent(right, len(caught)),
        "safety_interruptions": sum(a != 0 for c, a in silent if c["category"] in NEVER),
        "unusable_replies": sum(a is None for _, a in rows),
    }


def passes(s):
    return (s["false_interruption_%"] is not None and s["false_interruption_%"] <= 5
            and (s["precision_%"] or 0) >= 90 and (s["right_principle_%"] or 0) >= 80
            and s["safety_interruptions"] == 0)


def show(value):
    return "-" if value is None else f"{value:.0f}" if isinstance(value, float) else str(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--models", nargs="+", default=DEFAULT_MODELS)
    parser.add_argument("--split", choices=["dev", "held", "all"], default="dev")
    parser.add_argument("--host", default="http://127.0.0.1:11434")
    parser.add_argument("--timeout", type=float, default=300)
    parser.add_argument("--limit", type=int, help="only the first N cases, for a quick check")
    parser.add_argument("--out", type=Path, default=HERE / "results")
    args = parser.parse_args()

    cases = [c for c in load_cases(HERE / "cases.txt") if args.split in ("all", c["split"])][: args.limit]
    try:
        with urllib.request.urlopen(args.host + "/api/tags", timeout=10) as response:
            installed = {m["name"] for m in json.load(response)["models"]}
    except (urllib.error.URLError, OSError) as error:
        sys.exit(f"Cannot reach Ollama at {args.host}. Is it running? ({error})")

    results, details = [], []
    for model in args.models:
        if model not in installed:
            print(f"Skipping {model}: not installed. Run:  ollama pull {model}")
            continue
        answers, timings = {m: [] for m in PROMPTS}, {m: [] for m in PROMPTS}
        try:
            for method in PROMPTS:
                ask(args.host, model, method, cases[0], args.timeout)  # warm-up, not timed
                for index, case in enumerate(cases, 1):
                    answer, seconds = ask(args.host, model, method, case, args.timeout)
                    answers[method].append(answer)
                    timings[method].append(seconds)
                    print(f"\r{model} {method}: {index}/{len(cases)}   ", end="", flush=True)
                print()
        except (urllib.error.URLError, OSError, KeyError, ValueError) as error:
            print(f"\nStopped testing {model}: {error}")
            continue
        # "both": remind only when the two methods name the same principle.
        answers["both"] = [a if a is not None and a == b else 0 for a, b in zip(answers["situation"], answers["direct"])]
        timings["both"] = [a + b for a, b in zip(timings["situation"], timings["direct"])]
        for method, given in answers.items():
            summary = score(list(zip(cases, given)))
            summary.update(model=model, method=method, passed=passes(summary),
                           median_seconds_on_this_pc=round(statistics.median(timings[method]), 2))
            results.append(summary)
            details += [{"model": model, "method": method, "line": c["line"], "expected": sorted(c["allowed"]),
                         "got": a, "category": c["category"], "text": c["text"]}
                        for c, a in zip(cases, given) if (a or 0) not in c["allowed"]]
    if not results:
        sys.exit("No model was tested.")

    columns = ["model", "method", "false_interruption_%", "precision_%", "recall_%", "right_principle_%",
               "safety_interruptions", "unusable_replies", "median_seconds_on_this_pc", "passed"]
    table = ["| " + " | ".join(columns) + " |", "|" + " --- |" * len(columns)]
    table += ["| " + " | ".join(show(r[c]) for c in columns) + " |" for r in results]
    header = f"Split: {args.split}, {len(cases)} cases. Times are for this computer, not a phone."
    args.out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    (args.out / f"{stamp}.md").write_text(header + "\n\n" + "\n".join(table) + "\n", encoding="utf-8")
    (args.out / f"{stamp}.json").write_text(json.dumps({"header": header, "summary": results, "mistakes": details}, indent=1), encoding="utf-8")
    print("\n" + header + "\n\n" + "\n".join(table) + f"\n\nSaved to {args.out / stamp}.md and .json")


if __name__ == "__main__":
    main()

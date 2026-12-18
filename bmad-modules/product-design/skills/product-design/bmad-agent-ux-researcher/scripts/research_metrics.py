#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""research-metrics — the arithmetic of user research, so no figure is estimated by hand.

Every subcommand prints JSON with `inputs`, the results, and `notes`: plain-words limits of the
result, the sample size first. Percentages are only given from ten participants, with an
adjusted-Wald (Agresti-Coull) 95% interval; below ten the result stays a count ("3 of 5").

Subcommands:

  sus --responses '4,2,5,1,4,2,5,1,4,2' [--responses ...]
    One --responses per participant: ten answers from 1 to 5 in questionnaire order.
    Odd items contribute answer - 1, even items 5 - answer; the sum x 2.5 gives 0-100.
    Output: scores (per participant, in order), n, median, min, max, mean.

  success --successes N --n N [--assisted N]
    Task success. Assisted successes count as failures and are reported apart.
    Output: successes, n, assisted, label ("3 of 5"), percent and ci95 [low, high] (null under 10).

  times --seconds S [S ...]
    Time on task for successful attempts only. Output: n, median, min, max, geometric_mean.

  severity --impact blocks|slows|minor --frequency one|some|half [--critical-task] [--persistent]
    Severity 0-4 from impact x frequency; +1 (max 4) when the task is critical or the problem persists.

  ab --control-n N --control-conversions N --variant-n N --variant-conversions N [--alpha 0.05]
    Two-proportion z-test (pooled), two-sided. Output: control_rate, variant_rate, difference,
    relative_lift, ci95 of the difference (unpooled), z, p_value, significant.

  cardsort --csv PATH
    Rows `participant,card,group` (header optional). Output: participants, cards, pairs sorted by
    agreement: {a, b, together, of, share}, share = participants grouping a with b / participants.

  treetest --csv PATH
    Rows `participant,task,outcome`; outcome is direct_success, indirect_success, direct_fail,
    indirect_fail or skip. Output per task: n, successes, direct_successes, failures, skips,
    success label, success percent and ci95 (null under 10), directness among successes.

Exit 1 with `error: ...` on stderr for invalid input.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from itertools import combinations
from pathlib import Path

PERCENT_FROM = 10
Z95 = 1.959963984540054


class InputError(ValueError):
    pass


def adjusted_wald(successes: int, n: int) -> list[float]:
    """95% adjusted-Wald interval, as percentages bounded to 0-100."""
    z2 = Z95**2
    p = (successes + z2 / 2) / (n + z2)
    margin = Z95 * math.sqrt(p * (1 - p) / (n + z2))
    return [round(max(0.0, p - margin) * 100, 1), round(min(1.0, p + margin) * 100, 1)]


def rate(successes: int, n: int) -> dict:
    out = {"label": f"{successes} of {n}", "percent": None, "ci95": None}
    if n >= PERCENT_FROM:
        out["percent"] = round(successes / n * 100, 1)
        out["ci95"] = adjusted_wald(successes, n)
    return out


def small_sample_note(n: int) -> list[str]:
    if n < PERCENT_FROM:
        return [f"n = {n}: under {PERCENT_FROM}, report counts only, no percentage; the result describes this sample, not all users."]
    return [f"n = {n}: percentages carry the 95% interval; quote both."]


def cmd_sus(args) -> dict:
    scores = []
    for raw in args.responses:
        try:
            answers = [int(x) for x in raw.replace(" ", "").split(",")]
        except ValueError:
            raise InputError(f"--responses {raw!r} must be ten integers separated by commas")
        if len(answers) != 10 or any(a < 1 or a > 5 for a in answers):
            raise InputError(f"--responses {raw!r} must hold ten answers from 1 to 5")
        total = sum((a - 1) if i % 2 == 0 else (5 - a) for i, a in enumerate(answers))
        scores.append(total * 2.5)
    n = len(scores)
    notes = small_sample_note(n) + ["SUS is a 0-100 score, not a percentage; only the overall score is read, never single items."]
    if n < PERCENT_FROM:
        notes.append("Under ten respondents the score is indicative; give the median, range and n.")
    return {
        "inputs": {"responses": args.responses},
        "scores": scores,
        "n": n,
        "median": statistics.median(scores),
        "min": min(scores),
        "max": max(scores),
        "mean": round(statistics.fmean(scores), 1),
        "notes": notes,
    }


def cmd_success(args) -> dict:
    s, n, assisted = args.successes, args.n, args.assisted
    if n <= 0 or s < 0 or assisted < 0 or s + assisted > n:
        raise InputError("need n > 0 and 0 <= successes + assisted <= n")
    notes = small_sample_note(n)
    if assisted:
        notes.append(f"{assisted} assisted success(es) counted as failure and reported apart.")
    return {"inputs": vars(args) | {"func": None}, "successes": s, "n": n, "assisted": assisted, **rate(s, n), "notes": notes}


def cmd_times(args) -> dict:
    t = args.seconds
    if not t or any(x <= 0 for x in t):
        raise InputError("--seconds needs one or more positive times")
    return {
        "inputs": {"seconds": t},
        "n": len(t),
        "median": statistics.median(t),
        "min": min(t),
        "max": max(t),
        "geometric_mean": round(statistics.geometric_mean(t), 1),
        "notes": small_sample_note(len(t)) + ["Successful attempts only; failures and abandons are reported apart. Prefer the median on small samples."],
    }


SEVERITY = {
    ("blocks", "one"): 3, ("blocks", "some"): 3, ("blocks", "half"): 4,
    ("slows", "one"): 2, ("slows", "some"): 2, ("slows", "half"): 3,
    ("minor", "one"): 1, ("minor", "some"): 1, ("minor", "half"): 2,
}
SEVERITY_LABEL = {0: "not a problem", 1: "cosmetic", 2: "minor", 3: "major", 4: "blocking"}


def cmd_severity(args) -> dict:
    base = SEVERITY[(args.impact, args.frequency)]
    raised = min(4, base + (1 if (args.critical_task or args.persistent) else 0))
    return {
        "inputs": {k: v for k, v in vars(args).items() if k != "func"},
        "severity": raised,
        "label": SEVERITY_LABEL[raised],
        "notes": ["Severity is set after all sessions and kept apart from the effort to fix."],
    }


def cmd_ab(args) -> dict:
    n1, c1, n2, c2 = args.control_n, args.control_conversions, args.variant_n, args.variant_conversions
    if min(n1, n2) <= 0 or not (0 <= c1 <= n1 and 0 <= c2 <= n2):
        raise InputError("need positive sample sizes and 0 <= conversions <= sample size")
    if not 0 < args.alpha < 1:
        raise InputError("--alpha must be between 0 and 1")
    p1, p2 = c1 / n1, c2 / n2
    pooled = (c1 + c2) / (n1 + n2)
    se_pooled = math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    z = (p2 - p1) / se_pooled if se_pooled else 0.0
    p_value = math.erfc(abs(z) / math.sqrt(2))
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    diff = p2 - p1
    notes = [f"control n = {n1}, variant n = {n2}; two-sided test at alpha {args.alpha}."]
    if min(c1, n1 - c1, c2, n2 - c2) < 5:
        notes.append("Fewer than 5 conversions or non-conversions in a group: the normal approximation is unreliable.")
    notes.append("Significance says the difference is unlikely to be chance, not that it matters; check guardrails and the threshold set before the test.")
    return {
        "inputs": {k: v for k, v in vars(args).items() if k != "func"},
        "control_rate": round(p1 * 100, 2),
        "variant_rate": round(p2 * 100, 2),
        "difference": round(diff * 100, 2),
        "relative_lift": round(diff / p1 * 100, 1) if p1 else None,
        "ci95": [round((diff - Z95 * se) * 100, 2), round((diff + Z95 * se) * 100, 2)],
        "z": round(z, 3),
        "p_value": round(p_value, 4),
        "significant": p_value < args.alpha,
        "notes": notes,
    }


def read_rows(path: str, width: int, header_first: str) -> list[list[str]]:
    try:
        with Path(path).open(encoding="utf-8-sig", newline="") as f:
            rows = [[c.strip() for c in r] for r in csv.reader(f) if any(c.strip() for c in r)]
    except OSError as e:
        raise InputError(f"cannot read {path}: {e}")
    if rows and rows[0][0].lower() == header_first:
        rows = rows[1:]
    for r in rows:
        if len(r) < width or not all(r[:width]):
            raise InputError(f"{path}: every row needs {width} non-empty columns, got {r}")
    return [r[:width] for r in rows]


def cmd_cardsort(args) -> dict:
    rows = read_rows(args.csv, 3, "participant")
    groups: dict[str, dict[str, str]] = {}
    for participant, card, group in rows:
        groups.setdefault(participant, {})[card] = group
    cards = sorted({card for _, card, _ in rows})
    n = len(groups)
    if n == 0:
        raise InputError("no rows")
    pairs = []
    for a, b in combinations(cards, 2):
        of = sum(1 for g in groups.values() if a in g and b in g)
        together = sum(1 for g in groups.values() if a in g and b in g and g[a] == g[b])
        if of:
            pairs.append({"a": a, "b": b, "together": together, "of": of, "share": round(together / of, 2)})
    pairs.sort(key=lambda p: (-p["share"], -p["together"], p["a"], p["b"]))
    return {
        "inputs": {"csv": args.csv},
        "participants": n,
        "cards": cards,
        "pairs": pairs,
        "notes": small_sample_note(n) + ["Share is the agreement between participants who sorted both cards; group labels are read separately."],
    }


OUTCOMES = {"direct_success", "indirect_success", "direct_fail", "indirect_fail", "skip"}


def cmd_treetest(args) -> dict:
    rows = read_rows(args.csv, 3, "participant")
    tasks: dict[str, list[str]] = {}
    for _, task, outcome in rows:
        if outcome not in OUTCOMES:
            raise InputError(f"unknown outcome {outcome!r}; use one of {sorted(OUTCOMES)}")
        tasks.setdefault(task, []).append(outcome)
    out = []
    for task, results in tasks.items():
        n = len(results)
        succ = sum(r.endswith("success") for r in results)
        direct = results.count("direct_success")
        out.append({
            "task": task,
            "n": n,
            "successes": succ,
            "direct_successes": direct,
            "failures": sum(r.endswith("fail") for r in results),
            "skips": results.count("skip"),
            "success": rate(succ, n),
            "directness": f"{direct} of {succ} successes were direct" if succ else "no successes",
        })
    return {"inputs": {"csv": args.csv}, "tasks": out, "notes": small_sample_note(min(t["n"] for t in out)) if out else []}


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="User research arithmetic; prints JSON.", formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sus", help="System Usability Scale scores")
    s.add_argument("--responses", action="append", required=True)
    s.set_defaults(func=cmd_sus)
    s = sub.add_parser("success", help="task success with adjusted-Wald interval")
    s.add_argument("--successes", type=int, required=True)
    s.add_argument("--n", type=int, required=True)
    s.add_argument("--assisted", type=int, default=0)
    s.set_defaults(func=cmd_success)
    s = sub.add_parser("times", help="time on task, successes only")
    s.add_argument("--seconds", type=float, nargs="+", required=True)
    s.set_defaults(func=cmd_times)
    s = sub.add_parser("severity", help="0-4 severity of a usability problem")
    s.add_argument("--impact", choices=["blocks", "slows", "minor"], required=True)
    s.add_argument("--frequency", choices=["one", "some", "half"], required=True)
    s.add_argument("--critical-task", action="store_true")
    s.add_argument("--persistent", action="store_true")
    s.set_defaults(func=cmd_severity)
    s = sub.add_parser("ab", help="two-proportion test of an A/B result")
    for name in ("--control-n", "--control-conversions", "--variant-n", "--variant-conversions"):
        s.add_argument(name, type=int, required=True)
    s.add_argument("--alpha", type=float, default=0.05)
    s.set_defaults(func=cmd_ab)
    s = sub.add_parser("cardsort", help="pair agreement from a card sort")
    s.add_argument("--csv", required=True)
    s.set_defaults(func=cmd_cardsort)
    s = sub.add_parser("treetest", help="success and directness from a tree test")
    s.add_argument("--csv", required=True)
    s.set_defaults(func=cmd_treetest)
    return p


def main(argv: list[str]) -> int:
    args = parser().parse_args(argv)
    try:
        result = args.func(args)
    except InputError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    result["inputs"] = {k: v for k, v in result["inputs"].items() if k != "func"}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Aggregate pre-adjudicated binary evaluations; no model calls or external writes.

Exit codes: 0 PASS_ON_SAMPLE, 1 FAIL, 3 invalid input or command, 4 INCOMPLETE.
Code 2 is never used: Python returns it when the script itself cannot be found.
"""
import argparse
import json
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

MAX_BYTES = 5_000_000
OUTCOMES = {"pass", "fail", "blocked"}
PASS, FAIL, INVALID, INCOMPLETE = 0, 1, 3, 4


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate JSON key: {key}")
        obj[key] = value
    return obj


def reject_constant(value):
    raise ValueError(f"non-standard JSON constant: {value}")


def keys(obj, required, where):
    if not isinstance(obj, dict) or set(obj) != set(required):
        raise ValueError(f"{where}: expected exactly {', '.join(sorted(required))}")


def string(value, where):
    if not isinstance(value, str) or not value or value != value.strip():
        raise ValueError(f"{where}: expected a nonempty trimmed string")
    return value


def rate(value, where):
    if type(value) not in (int, Decimal) or not 0 <= value <= 1:
        raise ValueError(f"{where}: expected a finite number between 0 and 1")
    # Bound extreme exponents before converting decimals to integer ratios.
    if isinstance(value, Decimal) and (abs(value.as_tuple().exponent) > 1000
                                      or len(value.as_tuple().digits) > 1000):
        raise ValueError(f"{where}: numeric precision exceeds supported limit")
    return Fraction(value)


def counts(ids, results):
    items = [results[i] for i in ids if i in results]
    total = len(ids)
    passed = sum(item["outcome"] == "pass" for item in items)
    failed = sum(item["outcome"] == "fail" for item in items)
    blocked = sum(item["outcome"] == "blocked" for item in items)
    missing = total - len(items)
    critical = sum(item["critical_failure"] for item in items)
    return {
        "expected": total, "pass": passed, "fail": failed, "blocked": blocked,
        "missing": missing, "evaluated": passed + failed,
        "critical_failures": critical, "pass_rate_all_expected": passed / total,
        "coverage": (passed + failed) / total,
        "pass_rate_evaluated_only": passed / (passed + failed) if passed + failed else None,
    }


def score(data):
    keys(data, ("evaluation_id", "minimum_pass_rate", "minimum_slice_pass_rates",
                "expected", "results"), "root")
    evaluation_id = string(data["evaluation_id"], "evaluation_id")
    minimum = rate(data["minimum_pass_rate"], "minimum_pass_rate")
    if not isinstance(data["minimum_slice_pass_rates"], dict):
        raise ValueError("minimum_slice_pass_rates must be an object")
    slice_gates = {
        string(k, "slice gate name"): rate(v, f"slice gate {k}")
        for k, v in data["minimum_slice_pass_rates"].items()
    }
    if not isinstance(data["expected"], list) or not data["expected"]:
        raise ValueError("expected must be a nonempty list")
    if not isinstance(data["results"], list):
        raise ValueError("results must be a list")
    expected, groups = {}, {}
    for n, item in enumerate(data["expected"], 1):
        keys(item, ("id", "slice"), f"expected[{n}]")
        case_id = string(item["id"], f"expected[{n}].id")
        group = string(item["slice"], f"expected[{n}].slice")
        if case_id in expected:
            raise ValueError(f"duplicate expected ID: {case_id}")
        expected[case_id] = group
        groups.setdefault(group, []).append(case_id)
    if set(slice_gates) - set(groups):
        raise ValueError("slice gates must name nonempty expected slices")

    results = {}
    for n, item in enumerate(data["results"], 1):
        keys(item, ("id", "outcome", "critical_failure", "evidence_ref"), f"results[{n}]")
        case_id = string(item["id"], f"results[{n}].id")
        if case_id not in expected:
            raise ValueError(f"unknown result ID: {case_id}")
        if case_id in results:
            raise ValueError(f"duplicate result ID: {case_id}")
        outcome = item["outcome"]
        if not isinstance(outcome, str) or outcome not in OUTCOMES:
            raise ValueError(f"{case_id}: invalid outcome")
        critical = item["critical_failure"]
        if type(critical) is not bool or (critical and outcome != "fail"):
            raise ValueError(f"{case_id}: critical_failure must be boolean and true only for fail")
        string(item["evidence_ref"], f"{case_id}.evidence_ref")
        results[case_id] = item

    overall = counts(list(expected), results)
    slices = {group: counts(ids, results) for group, ids in sorted(groups.items())}
    missing = sorted(set(expected) - set(results))
    blocked = sorted(i for i, result in results.items() if result["outcome"] == "blocked")
    critical = sorted(i for i, result in results.items() if result["critical_failure"])
    thresholds_failed = []
    if Fraction(overall["pass"], overall["expected"]) < minimum:
        thresholds_failed.append("overall")
    for group, threshold in sorted(slice_gates.items()):
        s = slices[group]
        if Fraction(s["pass"], s["expected"]) < threshold:
            thresholds_failed.append(f"slice:{group}")

    reasons = []
    if critical:
        decision, exit_code = "FAIL", FAIL
        reasons.append("observed critical failure(s)")
    elif missing or blocked:
        decision, exit_code = "INCOMPLETE", INCOMPLETE
    elif thresholds_failed:
        decision, exit_code = "FAIL", FAIL
    else:
        decision, exit_code = "PASS_ON_SAMPLE", PASS
        reasons.append("all predeclared binary gates met on evaluated sample")
    if missing:
        reasons.append("expected results missing")
    if blocked:
        reasons.append("results blocked")
    if thresholds_failed:
        reasons.append("pass-rate gate(s) not met on all expected units")

    warnings = []
    if minimum == 0:
        warnings.append("minimum_pass_rate is 0, so the overall gate cannot fail")
    for group, s in slices.items():
        if slice_gates.get(group) == 0:
            warnings.append(f"slice '{group}' has a minimum of 0, so its gate cannot fail")
        elif group not in slice_gates and s["pass"] < s["expected"]:
            warnings.append(f"slice '{group}' has no gate and passed {s['pass']} of {s['expected']}")
    return {
        "evaluation_id": evaluation_id, "decision": decision, "reasons": reasons,
        "overall": overall, "slices": slices,
        "missing_ids": missing, "blocked_ids": blocked, "critical_failure_ids": critical,
        "unmet_rate_gates": thresholds_failed, "warnings": warnings,
        "note": "Observed binary outcomes only; no semantic, deployment or population assurance.",
    }, exit_code


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("results_json", type=Path)
    try:
        args = parser.parse_args()
    except SystemExit as exc:
        return INVALID if exc.code else 0
    try:
        with args.results_json.open("rb") as f:
            raw = f.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("input exceeds 5 MB limit")
        data = json.loads(raw.decode("utf-8"), parse_float=Decimal,
                          object_pairs_hook=unique_object, parse_constant=reject_constant)
        summary, code = score(data)
    except (OSError, UnicodeError, ValueError, ArithmeticError, RecursionError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return INVALID
    print(json.dumps(summary, indent=2, ensure_ascii=True, allow_nan=False))
    return code


if __name__ == "__main__":
    sys.exit(main())

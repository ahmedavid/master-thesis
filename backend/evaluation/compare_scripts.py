"""Compare a generated test script against an expected test script."""

import yaml


def compare_scripts(generated_yaml: str, expected_yaml: str) -> dict:
    """Compare generated vs expected YAML test scripts. Returns a metrics dict."""
    gen = yaml.safe_load(generated_yaml)
    exp = yaml.safe_load(expected_yaml)

    if not gen or not exp:
        return {"error": "Failed to parse one or both YAML files"}

    gen_script = gen.get("test_script", {})
    exp_script = exp.get("test_script", {})

    metrics = {}

    # Device name match
    gen_dut = gen_script.get("device_under_test", {})
    exp_dut = exp_script.get("device_under_test", {})
    metrics["device_name_match"] = gen_dut.get("name") == exp_dut.get("name")
    metrics["device_category_match"] = gen_dut.get("category") == exp_dut.get("category")

    # Instrument type coverage
    gen_inst_types = {i.get("type") for i in gen_script.get("setup", {}).get("instruments", [])}
    exp_inst_types = {i.get("type") for i in exp_script.get("setup", {}).get("instruments", [])}
    if exp_inst_types:
        metrics["instrument_precision"] = len(gen_inst_types & exp_inst_types) / len(gen_inst_types) if gen_inst_types else 0
        metrics["instrument_recall"] = len(gen_inst_types & exp_inst_types) / len(exp_inst_types)
    else:
        metrics["instrument_precision"] = 0
        metrics["instrument_recall"] = 0

    # Test count
    gen_tests = gen_script.get("tests", [])
    exp_tests = exp_script.get("tests", [])
    metrics["generated_test_count"] = len(gen_tests)
    metrics["expected_test_count"] = len(exp_tests)
    metrics["test_count_match"] = len(gen_tests) == len(exp_tests)

    # Assertion accuracy — match tests by index, then find best assertion match
    assertion_matches = 0
    assertion_total = 0
    for i, exp_test in enumerate(exp_tests):
        if i >= len(gen_tests):
            assertion_total += len(exp_test.get("assertions", []))
            continue

        gen_test = gen_tests[i]
        gen_assertions = list(gen_test.get("assertions", []))
        exp_assertions = exp_test.get("assertions", [])

        # For each expected assertion, find the best match from generated
        used_gen_indices = set()
        for exp_a in exp_assertions:
            assertion_total += 1
            best_idx = _find_best_match(exp_a, gen_assertions, used_gen_indices)
            if best_idx is not None:
                assertion_matches += 1
                used_gen_indices.add(best_idx)

    metrics["assertion_accuracy"] = assertion_matches / assertion_total if assertion_total else 0
    metrics["assertion_matches"] = assertion_matches
    metrics["assertion_total"] = assertion_total

    # Parameter accuracy — check that generated steps have populated parameters
    param_filled = 0
    param_total = 0
    for gen_test in gen_tests:
        for step in gen_test.get("steps", []):
            if step.get("action") in ("SET", "MEASURE"):
                param_total += 1
                params = step.get("parameters", {})
                if params and any(v is not None for v in params.values()):
                    param_filled += 1
    metrics["parameter_fill_rate"] = param_filled / param_total if param_total else 0
    metrics["parameters_filled"] = param_filled
    metrics["parameters_total"] = param_total

    # Structural validity checks
    metrics["has_setup"] = "setup" in gen_script
    metrics["has_teardown"] = "teardown" in gen_script
    metrics["all_tests_have_measure"] = all(
        any(s.get("action") == "MEASURE" for s in t.get("steps", []))
        for t in gen_tests
    )
    metrics["all_tests_have_assertions"] = all(
        len(t.get("assertions", [])) > 0 for t in gen_tests
    )

    return metrics


def _find_best_match(exp_a: dict, gen_assertions: list[dict], used: set) -> int | None:
    """Find the best matching generated assertion for an expected assertion.

    Tries in order:
    1. Exact match (same condition + same values)
    2. Same condition type + approximate values
    """
    exp_condition = exp_a.get("condition")

    for idx, gen_a in enumerate(gen_assertions):
        if idx in used:
            continue
        if gen_a.get("condition") != exp_condition:
            continue
        if _assertion_values_match(gen_a, exp_a, exp_condition):
            return idx

    return None


def _assertion_values_match(gen_a: dict, exp_a: dict, condition: str) -> bool:
    """Check if the numeric values of two assertions match."""
    if condition == "between":
        return (
            _approx(gen_a.get("min"), exp_a.get("min"))
            and _approx(gen_a.get("max"), exp_a.get("max"))
        )
    elif condition == "less_than":
        return _approx(gen_a.get("max"), exp_a.get("max"))
    elif condition == "greater_than":
        return _approx(gen_a.get("min"), exp_a.get("min"))
    elif condition == "equals":
        return _approx(gen_a.get("value"), exp_a.get("value"))
    return False


def _approx(a, b, rel_tol=0.05, abs_tol=1e-9) -> bool:
    """Check if two numeric values are approximately equal."""
    if a is None or b is None:
        return a is None and b is None
    try:
        a, b = float(a), float(b)
    except (TypeError, ValueError):
        return str(a) == str(b)
    if abs(b) < abs_tol:
        return abs(a - b) < abs_tol
    return abs(a - b) / max(abs(b), abs_tol) <= rel_tol

"""
Validation script for test case data.

Checks structural correctness of all test cases:
- All three files exist (test_description.md, datasheet.md, expected_test_script.yaml)
- YAML parses correctly
- Variables referenced in assertions are defined in MEASURE steps (save_as)
- Instrument IDs used in tests/initial_conditions/teardown are declared in setup.instruments
- Numeric bounds are valid (min < max for 'between' conditions)
- Test IDs are unique
- Instrument IDs are unique
- Every test has at least one MEASURE step and one assertion

Usage:
    python data/evaluation/validate_case.py
    python data/evaluation/validate_case.py data/cases/01_dc_power_supply
"""

import sys
import os
import yaml
from pathlib import Path


ALLOWED_INSTRUMENT_TYPES = {
    "digital_multimeter", "oscilloscope", "electronic_load", "power_supply",
    "signal_generator", "frequency_counter", "logic_analyzer", "source_measure_unit",
}

ALLOWED_MEASURE_COMMANDS = {
    "MEASURE_DC_VOLTAGE", "MEASURE_AC_VOLTAGE", "MEASURE_DC_CURRENT",
    "MEASURE_AC_CURRENT", "MEASURE_RESISTANCE", "MEASURE_FREQUENCY",
    "MEASURE_CAPACITANCE", "MEASURE_PEAK_TO_PEAK", "MEASURE_RMS",
    "MEASURE_DUTY_CYCLE", "MEASURE_RISE_TIME", "MEASURE_DIGITAL_STATE",
    "MEASURE_I2C_READ", "MEASURE_SPI_READ", "MEASURE_UART_READ",
}

ALLOWED_SET_COMMANDS = {
    "SET_VOLTAGE", "SET_CURRENT", "SET_RESISTANCE", "SET_FREQUENCY",
    "SET_DUTY_CYCLE", "SET_WAVEFORM", "OUTPUT_ON", "OUTPUT_OFF",
    "SET_MODE", "SET_RANGE", "SET_TRIGGER", "SET_DIGITAL_OUTPUT",
    "SEND_I2C_WRITE", "SEND_SPI_WRITE", "SEND_UART_WRITE",
}

ALLOWED_CONDITIONS = {"between", "greater_than", "less_than", "equals"}
ALLOWED_ACTIONS = {"SET", "WAIT", "MEASURE"}


class ValidationError:
    def __init__(self, file: str, message: str):
        self.file = file
        self.message = message

    def __str__(self):
        return f"  [{self.file}] {self.message}"


def validate_case(case_dir: Path) -> list[ValidationError]:
    """Validate a single test case directory. Returns list of errors."""
    errors = []
    case_name = case_dir.name

    # Check required files exist
    test_desc = case_dir / "test_description.md"
    datasheet = case_dir / "datasheet.md"
    test_script = case_dir / "expected_test_script.yaml"

    for f in [test_desc, datasheet, test_script]:
        if not f.exists():
            errors.append(ValidationError(case_name, f"Missing file: {f.name}"))

    if not test_script.exists():
        return errors  # Can't validate further without the YAML

    # Check test_description.md has required sections
    if test_desc.exists():
        td_content = test_desc.read_text(encoding="utf-8")
        required_sections = [
            "Device Under Test",
            "Test Equipment Required",
            "Test Conditions",
            "Test Procedures",
        ]
        for section in required_sections:
            if section not in td_content:
                errors.append(ValidationError(
                    "test_description.md",
                    f"Missing required section: '{section}'"
                ))

    # Check datasheet.md has required sections
    if datasheet.exists():
        ds_content = datasheet.read_text(encoding="utf-8")
        required_sections = [
            "General Description",
            "Key Features",
            "Pin Configuration",
            "Electrical Characteristics",
        ]
        for section in required_sections:
            if section not in ds_content:
                errors.append(ValidationError(
                    "datasheet.md",
                    f"Missing required section: '{section}'"
                ))

    # Parse and validate YAML
    try:
        with open(test_script, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        errors.append(ValidationError("expected_test_script.yaml", f"YAML parse error: {e}"))
        return errors

    if not data or "test_script" not in data:
        errors.append(ValidationError("expected_test_script.yaml", "Missing top-level 'test_script' key"))
        return errors

    script = data["test_script"]

    # Check required top-level fields
    for field in ["name", "version", "device_under_test", "setup", "tests", "teardown"]:
        if field not in script:
            errors.append(ValidationError("expected_test_script.yaml", f"Missing required field: '{field}'"))

    if "setup" not in script or "tests" not in script:
        return errors  # Can't validate further

    setup = script["setup"]

    # Validate instruments
    declared_instruments = set()
    if "instruments" in setup:
        for inst in setup["instruments"]:
            inst_id = inst.get("id")
            inst_type = inst.get("type")
            if not inst_id:
                errors.append(ValidationError("expected_test_script.yaml", "Instrument missing 'id'"))
            if inst_id in declared_instruments:
                errors.append(ValidationError("expected_test_script.yaml", f"Duplicate instrument ID: '{inst_id}'"))
            declared_instruments.add(inst_id)
            if inst_type and inst_type not in ALLOWED_INSTRUMENT_TYPES:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Unknown instrument type '{inst_type}' for '{inst_id}'"
                ))
            if "connection" not in inst:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Instrument '{inst_id}' missing 'connection'"
                ))

    # Check instruments used in initial_conditions
    if "initial_conditions" in setup:
        for ic in setup["initial_conditions"]:
            inst_ref = ic.get("instrument")
            if inst_ref and inst_ref not in declared_instruments:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"initial_conditions references undeclared instrument: '{inst_ref}'"
                ))

    # Validate tests
    test_ids = set()
    for test in script["tests"]:
        test_id = test.get("id", "<unknown>")

        # Unique test ID
        if test_id in test_ids:
            errors.append(ValidationError("expected_test_script.yaml", f"Duplicate test ID: '{test_id}'"))
        test_ids.add(test_id)

        # Required fields
        for field in ["id", "name", "description", "steps", "assertions"]:
            if field not in test:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Test '{test_id}' missing required field: '{field}'"
                ))

        if "steps" not in test or "assertions" not in test:
            continue

        # Validate steps and collect save_as variables
        save_as_vars = set()
        has_measure = False

        for i, step in enumerate(test["steps"]):
            action = step.get("action")
            if action not in ALLOWED_ACTIONS:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Test '{test_id}' step {i}: unknown action '{action}'"
                ))
                continue

            if action == "SET":
                inst_ref = step.get("instrument")
                if inst_ref and inst_ref not in declared_instruments:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' step {i}: references undeclared instrument '{inst_ref}'"
                    ))
                cmd = step.get("command")
                if cmd and cmd not in ALLOWED_SET_COMMANDS:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' step {i}: unknown SET command '{cmd}'"
                    ))

            elif action == "WAIT":
                if "duration_seconds" not in step:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' step {i}: WAIT missing 'duration_seconds'"
                    ))

            elif action == "MEASURE":
                has_measure = True
                inst_ref = step.get("instrument")
                if inst_ref and inst_ref not in declared_instruments:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' step {i}: references undeclared instrument '{inst_ref}'"
                    ))
                cmd = step.get("command")
                if cmd and cmd not in ALLOWED_MEASURE_COMMANDS:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' step {i}: unknown MEASURE command '{cmd}'"
                    ))
                var_name = step.get("save_as")
                if not var_name:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' step {i}: MEASURE missing 'save_as'"
                    ))
                else:
                    if var_name in save_as_vars:
                        errors.append(ValidationError(
                            "expected_test_script.yaml",
                            f"Test '{test_id}': duplicate save_as '{var_name}'"
                        ))
                    save_as_vars.add(var_name)

        if not has_measure:
            errors.append(ValidationError(
                "expected_test_script.yaml",
                f"Test '{test_id}' has no MEASURE steps"
            ))

        # Validate assertions
        if not test["assertions"]:
            errors.append(ValidationError(
                "expected_test_script.yaml",
                f"Test '{test_id}' has no assertions"
            ))

        for j, assertion in enumerate(test["assertions"]):
            var = assertion.get("variable")
            if var and var not in save_as_vars:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Test '{test_id}' assertion {j}: variable '{var}' not defined by any save_as"
                ))

            condition = assertion.get("condition")
            if condition not in ALLOWED_CONDITIONS:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Test '{test_id}' assertion {j}: unknown condition '{condition}'"
                ))

            if condition == "between":
                min_val = assertion.get("min")
                max_val = assertion.get("max")
                if min_val is None or max_val is None:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' assertion {j}: 'between' requires both 'min' and 'max'"
                    ))
                elif min_val >= max_val:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' assertion {j}: min ({min_val}) >= max ({max_val})"
                    ))

            elif condition == "less_than":
                if assertion.get("max") is None:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' assertion {j}: 'less_than' requires 'max'"
                    ))

            elif condition == "greater_than":
                if assertion.get("min") is None:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' assertion {j}: 'greater_than' requires 'min'"
                    ))

            elif condition == "equals":
                if assertion.get("value") is None:
                    errors.append(ValidationError(
                        "expected_test_script.yaml",
                        f"Test '{test_id}' assertion {j}: 'equals' requires 'value'"
                    ))

            if "on_fail" not in assertion:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Test '{test_id}' assertion {j}: missing 'on_fail'"
                ))

    # Validate teardown instrument references
    if "teardown" in script:
        for i, td in enumerate(script["teardown"]):
            inst_ref = td.get("instrument")
            if inst_ref and inst_ref not in declared_instruments:
                errors.append(ValidationError(
                    "expected_test_script.yaml",
                    f"Teardown step {i}: references undeclared instrument '{inst_ref}'"
                ))

    return errors


def main():
    # Determine which cases to validate
    if len(sys.argv) > 1:
        case_dirs = [Path(sys.argv[1])]
    else:
        data_dir = Path(__file__).parent.parent / "cases"
        if not data_dir.exists():
            print(f"Error: Cases directory not found: {data_dir}")
            sys.exit(1)
        case_dirs = sorted([d for d in data_dir.iterdir() if d.is_dir()])

    if not case_dirs:
        print("No test cases found.")
        sys.exit(1)

    total_errors = 0
    total_cases = 0

    for case_dir in case_dirs:
        total_cases += 1
        errors = validate_case(case_dir)

        if errors:
            print(f"\nFAIL: {case_dir.name} ({len(errors)} error(s))")
            for err in errors:
                print(f"  {err}")
            total_errors += len(errors)
        else:
            print(f"PASS: {case_dir.name}")

    failed_cases = sum(1 for d in case_dirs if validate_case(d))
    passed_cases = total_cases - failed_cases

    print(f"\n{'='*60}")
    print(f"Results: {total_cases} cases, {passed_cases} passed, {failed_cases} failed")
    print(f"Total errors: {total_errors}")

    sys.exit(0 if total_errors == 0 else 1)


if __name__ == "__main__":
    main()

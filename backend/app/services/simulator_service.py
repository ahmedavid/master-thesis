"""Test script simulator — executes a YAML test script against a KG-driven virtual device model."""

import random
from datetime import datetime

import yaml as yaml_lib

from app.models.simulation import (
    AssertionResult,
    SimulationResult,
    StepLog,
    TestResult,
)
from app.models.test_script import Assertion, MeasureStep, SetStep, TestScriptWrapper
from app.services.kg_service import get_project_context


async def run_simulation(project_id: int, yaml_content: str) -> SimulationResult:
    """Parse a YAML test script and simulate execution against KG-driven device model."""

    # 1. Parse YAML into Pydantic models
    raw = yaml_lib.safe_load(yaml_content)
    wrapper = TestScriptWrapper.model_validate(raw)
    script = wrapper.test_script

    # 2. Load KG context and build lookup maps
    test_param_map, test_procedure_map = await _load_kg_context(project_id)

    # 3. Initialize instrument state from setup.initial_conditions
    instrument_state: dict[str, dict] = {}
    for ic in script.setup.initial_conditions:
        _apply_instrument_command(instrument_state, ic.instrument, ic.command, ic.parameters)

    # 4. Execute each test
    test_results: list[TestResult] = []
    total_simulated_time = script.setup.warmup.duration_seconds if script.setup.warmup else 0.0

    for test in script.tests:
        step_logs: list[StepLog] = []
        measurements: dict[str, float] = {}

        for step in test.steps:
            if step.action == "SET":
                assert isinstance(step, SetStep)
                _apply_instrument_command(
                    instrument_state, step.instrument, step.command, step.parameters
                )
                step_logs.append(StepLog(
                    action="SET",
                    instrument=step.instrument,
                    command=step.command,
                    parameters=step.parameters.model_dump(exclude_none=True) if step.parameters else {},
                ))

            elif step.action == "WAIT":
                total_simulated_time += step.duration_seconds
                step_logs.append(StepLog(
                    action="WAIT",
                    duration_seconds=step.duration_seconds,
                ))

            elif step.action == "MEASURE":
                assert isinstance(step, MeasureStep)
                value = _generate_measurement(
                    step, test.id,
                    test_param_map, test_procedure_map,
                    instrument_state,
                )
                measurements[step.save_as] = value
                step_logs.append(StepLog(
                    action="MEASURE",
                    instrument=step.instrument,
                    command=step.command,
                    parameters=step.parameters.model_dump(exclude_none=True) if step.parameters else {},
                    result=round(value, 6),
                    save_as=step.save_as,
                ))

        # Evaluate assertions
        assertion_results = [
            _evaluate_assertion(a, measurements) for a in test.assertions
        ]

        # Test passes if all FAIL-level assertions pass (WARN failures don't fail the test)
        test_passed = all(
            ar.passed or ar.on_fail == "WARN" for ar in assertion_results
        )

        test_results.append(TestResult(
            test_id=test.id,
            test_name=test.name,
            status="PASS" if test_passed else "FAIL",
            assertions=assertion_results,
            steps_executed=step_logs,
        ))

    # 5. Build overall result
    passed = sum(1 for t in test_results if t.status == "PASS")
    failed = sum(1 for t in test_results if t.status == "FAIL")

    return SimulationResult(
        project_id=project_id,
        script_name=script.name,
        timestamp=datetime.utcnow(),
        overall_status="PASS" if failed == 0 else "FAIL",
        tests_passed=passed,
        tests_failed=failed,
        tests_total=len(test_results),
        duration_simulated_seconds=round(total_simulated_time, 2),
        test_results=test_results,
    )


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

async def _load_kg_context(project_id: int) -> tuple[dict[str, list[dict]], dict[str, dict]]:
    """Load KG data and build lookup maps for measurement generation."""
    context = await get_project_context(project_id)

    test_param_map: dict[str, list[dict]] = {}
    test_procedure_map: dict[str, dict] = {}

    for row in context.get("tests", []):
        tp = row.get("tp", {})
        tid = tp.get("test_id", "")
        test_procedure_map[tid] = tp
        test_param_map[tid] = row.get("linked_params", [])

    return test_param_map, test_procedure_map


def _apply_instrument_command(
    instrument_state: dict[str, dict],
    instrument: str,
    command: str,
    parameters,
) -> None:
    """Apply a SET command to the virtual instrument state."""
    if instrument not in instrument_state:
        instrument_state[instrument] = {}

    if parameters:
        params = parameters.model_dump(exclude_none=True) if hasattr(parameters, "model_dump") else {}
        instrument_state[instrument].update(params)

    instrument_state[instrument]["_last_command"] = command


def _generate_measurement(
    step: MeasureStep,
    test_id: str,
    test_param_map: dict[str, list[dict]],
    test_procedure_map: dict[str, dict],
    instrument_state: dict[str, dict],
) -> float:
    """Generate a realistic measurement value from KG electrical parameters."""

    # Strategy 1: Match save_as to a linked ElectricalParameter
    linked_params = test_param_map.get(test_id, [])
    matched_param = _match_parameter(step.save_as, linked_params)

    if matched_param:
        return _value_from_parameter(matched_param)

    # Strategy 2: Fall back to TestProcedure pass criteria
    tp = test_procedure_map.get(test_id, {})
    pass_min = tp.get("pass_min")
    pass_max = tp.get("pass_max")
    pass_value = tp.get("pass_value")

    if pass_value is not None:
        noise = random.gauss(0, abs(pass_value) * 0.001) if pass_value != 0 else 0
        return pass_value + noise

    if pass_min is not None and pass_max is not None:
        midpoint = (pass_min + pass_max) / 2
        spread = (pass_max - pass_min) / 2
        value = random.gauss(midpoint, spread / 4)
        return max(pass_min, min(pass_max, value))

    if pass_min is not None:
        margin = abs(pass_min) * 0.05 if pass_min != 0 else 0.1
        return pass_min + abs(random.gauss(margin, margin / 3))

    if pass_max is not None:
        margin = abs(pass_max) * 0.05 if pass_max != 0 else 0.1
        return pass_max - abs(random.gauss(margin, margin / 3))

    # Strategy 3: Last resort
    return 0.0


def _match_parameter(save_as: str, params: list[dict]) -> dict | None:
    """Match a save_as variable name to an ElectricalParameter by symbol or name."""
    save_lower = save_as.lower()

    # Try symbol match first (shorter, more specific)
    for p in params:
        symbol = (p.get("symbol") or "").lower()
        if symbol and (symbol in save_lower or save_lower in symbol):
            return p

    # Try name match (broader)
    for p in params:
        name = (p.get("name") or "").lower().replace(" ", "_")
        if name and (name in save_lower or save_lower in name):
            return p

    return None


def _value_from_parameter(param: dict) -> float:
    """Generate a value using min/typ/max from an ElectricalParameter."""
    typ = param.get("typ")
    p_min = param.get("min")
    p_max = param.get("max")

    if typ is not None:
        if p_min is not None and p_max is not None:
            std = (p_max - p_min) / 6  # 99.7% within bounds
            value = random.gauss(typ, std)
            return max(p_min, min(p_max, value))
        else:
            noise = abs(typ) * 0.005 if typ != 0 else 0.001
            return random.gauss(typ, noise)

    if p_min is not None and p_max is not None:
        midpoint = (p_min + p_max) / 2
        std = (p_max - p_min) / 6
        value = random.gauss(midpoint, std)
        return max(p_min, min(p_max, value))

    if p_min is not None:
        return p_min + abs(random.gauss(0, abs(p_min) * 0.02))
    if p_max is not None:
        return p_max - abs(random.gauss(0, abs(p_max) * 0.02))

    return 0.0


def _evaluate_assertion(
    assertion: Assertion,
    measurements: dict[str, float],
) -> AssertionResult:
    """Evaluate a single assertion against measured values."""
    measured = measurements.get(assertion.variable, 0.0)

    if assertion.condition == "between":
        passed = (
            assertion.min is not None
            and assertion.max is not None
            and assertion.min <= measured <= assertion.max
        )
    elif assertion.condition == "greater_than":
        passed = assertion.min is not None and measured > assertion.min
    elif assertion.condition == "less_than":
        passed = assertion.max is not None and measured < assertion.max
    elif assertion.condition == "equals":
        tolerance = abs(assertion.value) * 0.001 if assertion.value else 0.001
        passed = assertion.value is not None and abs(measured - assertion.value) < tolerance
    else:
        passed = False

    return AssertionResult(
        variable=assertion.variable,
        measured_value=round(measured, 6),
        condition=assertion.condition,
        expected_min=assertion.min,
        expected_max=assertion.max,
        expected_value=assertion.value,
        unit=assertion.unit,
        passed=passed,
        on_fail=assertion.on_fail,
    )

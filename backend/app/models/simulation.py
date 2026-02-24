"""Pydantic models for simulation results."""

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


class StepLog(BaseModel):
    """Log entry for a single executed step."""
    action: Literal["SET", "WAIT", "MEASURE"]
    instrument: str | None = None
    command: str | None = None
    parameters: dict[str, Any] | None = None
    result: float | None = None
    save_as: str | None = None
    duration_seconds: float | None = None


class AssertionResult(BaseModel):
    """Result of evaluating a single assertion."""
    variable: str
    measured_value: float
    condition: Literal["between", "greater_than", "less_than", "equals"]
    expected_min: float | None = None
    expected_max: float | None = None
    expected_value: float | None = None
    unit: str
    passed: bool
    on_fail: Literal["FAIL", "WARN"]


class TestResult(BaseModel):
    """Result for a single test procedure."""
    test_id: str
    test_name: str
    status: Literal["PASS", "FAIL"]
    assertions: list[AssertionResult]
    steps_executed: list[StepLog]


class SimulationResult(BaseModel):
    """Top-level simulation result."""
    project_id: int
    script_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    overall_status: Literal["PASS", "FAIL"]
    tests_passed: int
    tests_failed: int
    tests_total: int
    duration_simulated_seconds: float
    test_results: list[TestResult]

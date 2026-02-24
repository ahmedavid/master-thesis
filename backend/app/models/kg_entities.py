"""Pydantic models for Knowledge Graph entity extraction.

The LLM extracts these entities from test_description.md + datasheet.md
and they get persisted as nodes/relationships in Neo4j.
"""

from pydantic import BaseModel, Field


class Device(BaseModel):
    name: str = Field(description="Device model identifier (e.g., 'PSU-5V1A')")
    category: str = Field(description="Device category (e.g., 'DC Power Supply')")
    description: str = Field(description="Brief functional description")


class Pin(BaseModel):
    number: int | str = Field(description="Pin number or label")
    name: str = Field(description="Pin name (e.g., 'VIN', 'GND')")
    pin_type: str = Field(description="Pin type: Power, Ground, Output, Input, Control, Status, NC")
    description: str = Field(description="Pin function description")


class ElectricalParameter(BaseModel):
    name: str = Field(description="Parameter name (e.g., 'Output Voltage')")
    symbol: str = Field(description="Symbol (e.g., 'VOUT')")
    condition: str = Field(description="Test condition (e.g., 'VIN=12V, IOUT=0A')")
    min: float | None = Field(default=None, description="Minimum value")
    typ: float | None = Field(default=None, description="Typical value")
    max: float | None = Field(default=None, description="Maximum value")
    unit: str = Field(description="Unit of measurement")


class AbsoluteMaxRating(BaseModel):
    parameter: str = Field(description="Parameter name")
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    unit: str = Field(description="Unit")


class ProtectionFeature(BaseModel):
    name: str = Field(description="Protection feature name")
    description: str = Field(description="How the protection works")


class TestStep(BaseModel):
    """A single structured step within a test procedure."""
    test_id: str = Field(description="test_id of the parent TestProcedure this step belongs to")
    step_order: int = Field(description="0-based position of this step within the test")
    action: str = Field(description="Action type: SET, WAIT, or MEASURE")
    instrument: str | None = Field(default=None, description="Instrument abbreviation (DMM, PSU, ELOAD, SCOPE, SMU, SIGGEN, FCNTR, LOGIC). Null for WAIT.")
    command: str | None = Field(default=None, description="Command (e.g. SET_VOLTAGE, MEASURE_DC_VOLTAGE, OUTPUT_ON). Null for WAIT.")
    parameters_json: str | None = Field(
        default="{}",
        description=(
            'JSON object string of command parameters. Examples: '
            '\'{"voltage": 12.0, "current_limit": 2.0}\', '
            '\'{"current": 1.0}\', '
            '\'{"range": 10.0, "resolution": 0.001}\', '
            '\'{"mode": "CC"}\', '
            '\'{"pin": "SHDN", "state": "high"}\'. '
            'Use "{}" for commands with no parameters (e.g. OUTPUT_ON, OUTPUT_OFF). '
            'Use null or "{}" for WAIT steps.'
        ),
    )
    duration_seconds: float | None = Field(default=None, description="Duration in seconds. Only for WAIT steps.")
    save_as: str | None = Field(default=None, description="Variable name to store measurement result. Only for MEASURE steps.")


class TestProcedure(BaseModel):
    test_id: str = Field(description="Test identifier (e.g., 'Test 1')")
    name: str = Field(description="Short test name")
    description: str = Field(description="What this test verifies")
    setup: str = Field(description="Test setup conditions")
    measurement: str = Field(description="What is measured and how")
    pass_min: float | None = Field(default=None, description="Minimum pass value")
    pass_max: float | None = Field(default=None, description="Maximum pass value")
    pass_value: float | None = Field(default=None, description="Exact pass value (for equals)")
    pass_condition: str = Field(description="Condition type: between, greater_than, less_than, equals")
    pass_unit: str = Field(description="Unit for the pass criteria")
    on_fail: str = Field(default="FAIL", description="FAIL or WARN")


class Instrument(BaseModel):
    name: str = Field(description="Instrument name (e.g., 'Digital Multimeter')")
    abbreviation: str = Field(description="Short ID (e.g., 'DMM')")
    purpose: str = Field(description="What it's used for in the test")


class TestCondition(BaseModel):
    name: str = Field(description="Condition name (e.g., 'Ambient Temperature')")
    value: str = Field(description="Condition value (e.g., '25C +/- 5C')")


class ParameterTestLink(BaseModel):
    parameter_symbol: str = Field(description="Symbol from ElectricalParameter")
    test_id: str = Field(description="test_id from TestProcedure that tests this parameter")


class TestInstrumentLink(BaseModel):
    test_id: str = Field(description="test_id from TestProcedure")
    instrument_abbreviation: str = Field(description="abbreviation from Instrument used in this test")


class ExtractionResult(BaseModel):
    """Complete extraction result from both documents."""
    device: Device
    pins: list[Pin] = Field(default_factory=list)
    electrical_parameters: list[ElectricalParameter] = Field(default_factory=list)
    absolute_max_ratings: list[AbsoluteMaxRating] = Field(default_factory=list)
    protection_features: list[ProtectionFeature] = Field(default_factory=list)
    test_procedures: list[TestProcedure] = Field(default_factory=list)
    test_steps: list[TestStep] = Field(default_factory=list)
    instruments: list[Instrument] = Field(default_factory=list)
    test_conditions: list[TestCondition] = Field(default_factory=list)
    parameter_test_links: list[ParameterTestLink] = Field(default_factory=list)
    test_instrument_links: list[TestInstrumentLink] = Field(default_factory=list)

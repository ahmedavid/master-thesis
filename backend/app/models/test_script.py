"""Pydantic models matching the YAML test script schema exactly.

Used as structured output target for the script generation LLM call.
"""

from typing import Literal
from pydantic import BaseModel, Field


class DeviceUnderTest(BaseModel):
    name: str
    category: str


class InstrumentDeclaration(BaseModel):
    id: str
    type: Literal[
        "digital_multimeter", "oscilloscope", "electronic_load", "power_supply",
        "signal_generator", "frequency_counter", "logic_analyzer", "source_measure_unit",
    ]
    connection: str


class StepParameters(BaseModel):
    """Explicit parameter fields for instrument commands.
    Only populate the fields relevant to the command being used."""
    voltage: float | None = Field(default=None, description="Voltage in V (for SET_VOLTAGE)")
    current: float | None = Field(default=None, description="Current in A (for SET_CURRENT)")
    current_limit: float | None = Field(default=None, description="Current limit in A (for SET_VOLTAGE)")
    resistance: float | None = Field(default=None, description="Resistance in Ohms (for SET_RESISTANCE)")
    frequency: float | None = Field(default=None, description="Frequency in Hz (for SET_FREQUENCY)")
    duty_cycle: float | None = Field(default=None, description="Duty cycle as fraction 0-1 (for SET_DUTY_CYCLE)")
    mode: str | None = Field(default=None, description="Mode string e.g. 'CC', 'CV', 'CR' (for SET_MODE)")
    range: float | None = Field(default=None, description="Measurement range (for MEASURE commands)")
    resolution: float | None = Field(default=None, description="Measurement resolution (for MEASURE commands)")
    pin: str | None = Field(default=None, description="Digital pin name (for SET_DIGITAL_OUTPUT)")
    state: str | None = Field(default=None, description="Digital state 'high'/'low' (for SET_DIGITAL_OUTPUT)")
    coupling: str | None = Field(default=None, description="Coupling mode e.g. 'AC', 'DC' (for oscilloscope)")
    channel: int | None = Field(default=None, description="Channel number (for oscilloscope/scope)")
    bandwidth_limit_mhz: float | None = Field(default=None, description="Bandwidth limit in MHz")
    waveform: str | None = Field(default=None, description="Waveform type (for SET_WAVEFORM)")
    trigger_level: float | None = Field(default=None, description="Trigger level in V")
    address: int | None = Field(default=None, description="I2C/SPI device address")
    register_address: int | None = Field(default=None, description="Register address for I2C/SPI")
    data: str | None = Field(default=None, description="Data payload for I2C/SPI/UART writes")


class InstrumentCommand(BaseModel):
    instrument: str
    command: str
    parameters: StepParameters | None = None


class Warmup(BaseModel):
    duration_seconds: float


class Setup(BaseModel):
    instruments: list[InstrumentDeclaration]
    initial_conditions: list[InstrumentCommand] = Field(default_factory=list)
    warmup: Warmup | None = None


class SetStep(BaseModel):
    action: Literal["SET"] = "SET"
    instrument: str
    command: str
    parameters: StepParameters | None = None


class WaitStep(BaseModel):
    action: Literal["WAIT"] = "WAIT"
    duration_seconds: float


class MeasureStep(BaseModel):
    action: Literal["MEASURE"] = "MEASURE"
    instrument: str
    command: str
    parameters: StepParameters | None = None
    save_as: str


class Assertion(BaseModel):
    variable: str
    condition: Literal["between", "greater_than", "less_than", "equals"]
    min: float | None = None
    max: float | None = None
    value: float | None = None
    unit: str
    on_fail: Literal["FAIL", "WARN"] = "FAIL"


class TestProcedure(BaseModel):
    id: str
    name: str
    description: str
    steps: list[SetStep | WaitStep | MeasureStep]
    assertions: list[Assertion]


class TestScript(BaseModel):
    name: str
    version: str = "1.0"
    device_under_test: DeviceUnderTest
    setup: Setup
    tests: list[TestProcedure]
    teardown: list[InstrumentCommand] = Field(default_factory=list)


class TestScriptWrapper(BaseModel):
    """Top-level wrapper matching the YAML structure: test_script: {...}"""
    test_script: TestScript

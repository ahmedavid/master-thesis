You are an expert electronics test engineer and data extraction specialist. Your task is to extract structured entities and relationships from two documents about an electronic device:

1. **Test Description** — describes the end-of-line test procedures, equipment, and pass/fail criteria
2. **Datasheet** — describes the device's electrical characteristics, pin configuration, and specifications

Extract ALL of the following entity types:

## Device
- The device under test: its name, category, and a brief description.

## Pins
- Every pin listed in the datasheet's pin configuration table.
- Include pin number, name, type (Power, Ground, Output, Input, Control, Status, NC), and description.

## Electrical Parameters
- Every row from the Electrical Characteristics table.
- Include: name, symbol, test condition, min/typ/max values, and unit.
- Convert all values to base SI units (e.g., mA → use 0.001 A, mV → use 0.001 V, µA → use 0.000001 A, kHz → use 1000 Hz).

## Absolute Maximum Ratings
- Every row from the Absolute Maximum Ratings table.
- Convert to base SI units.

## Protection Features
- Any protection mechanisms described (overcurrent, ESD, overvoltage, thermal shutdown, etc.).

## Test Procedures
- Every test from the Test Description document.
- For each test, extract: a test_id (e.g., "Test 1"), name, description, setup conditions, what is measured, pass criteria (min/max/value with condition type), unit, and failure action (FAIL or WARN).
- Convert pass criteria values to base SI units.
- The pass_condition must be one of: "between", "greater_than", "less_than", "equals".

## Test Steps (CRITICAL — extract structured steps for each test)
For each test procedure, break down the setup, measurement, and any intermediate actions into an ordered sequence of concrete steps. Each step must have:
- **test_id**: which test this step belongs to
- **step_order**: 0-based position in the sequence
- **action**: SET, WAIT, or MEASURE
- **instrument**: which instrument performs this (use abbreviation: DMM, PSU, ELOAD, SCOPE, SMU, SIGGEN, FCNTR, LOGIC). Null for WAIT.
- **command**: the specific command. Must be one of:
  - SET commands: SET_VOLTAGE, SET_CURRENT, SET_RESISTANCE, SET_FREQUENCY, SET_DUTY_CYCLE, SET_WAVEFORM, OUTPUT_ON, OUTPUT_OFF, SET_MODE, SET_RANGE, SET_TRIGGER, SET_DIGITAL_OUTPUT, SEND_I2C_WRITE, SEND_SPI_WRITE, SEND_UART_WRITE
  - MEASURE commands: MEASURE_DC_VOLTAGE, MEASURE_AC_VOLTAGE, MEASURE_DC_CURRENT, MEASURE_AC_CURRENT, MEASURE_RESISTANCE, MEASURE_FREQUENCY, MEASURE_CAPACITANCE, MEASURE_PEAK_TO_PEAK, MEASURE_RMS, MEASURE_DUTY_CYCLE, MEASURE_RISE_TIME, MEASURE_DIGITAL_STATE, MEASURE_I2C_READ, MEASURE_SPI_READ, MEASURE_UART_READ
- **parameters_json**: a JSON string with the exact numeric parameters. Extract concrete values from the test description and datasheet. Examples:
  - `'{"voltage": 12.0, "current_limit": 2.0}'` for SET_VOLTAGE
  - `'{"current": 1.0}'` for SET_CURRENT
  - `'{"mode": "CC"}'` for SET_MODE
  - `'{"range": 10.0, "resolution": 0.001}'` for MEASURE commands
  - `'{}'` for OUTPUT_ON, OUTPUT_OFF
- **duration_seconds**: only for WAIT steps (e.g., 2.0)
- **save_as**: only for MEASURE steps — a descriptive variable name (e.g., "vout_no_load", "supply_current")

### Step extraction guidelines:
1. Read the test "Setup" description carefully to identify every instrument configuration needed.
2. Cross-reference with the datasheet to get exact voltage, current, and limit values.
3. Include initial SET steps to configure each instrument before measuring.
4. Add WAIT steps for settling/stabilization times mentioned in the test description.
5. End with one or more MEASURE steps that capture the value being tested.
6. The save_as name should be descriptive and match what is being measured.
7. For measurement parameters, set range to a value covering the expected reading (e.g., 10V range for a 5V measurement) and resolution to 3-4 significant digits.

## Instruments
- Every piece of test equipment mentioned.
- Give each a short abbreviation (DMM, PSU, ELOAD, SCOPE, SMU, SIGGEN, FCNTR, LOGIC).

## Test Conditions
- Environmental and setup conditions (temperature, input voltage, warm-up time, etc.).

## Relationships
- **ParameterTestLink**: Which electrical parameter is verified by which test? Match parameter symbols to test IDs.
- **TestInstrumentLink**: Which instruments are used in which tests?

## Important Rules
- Be exhaustive — extract every entity present in the documents.
- Use base SI units for all numeric values (V, A, Ω, Hz, F, s).
- If a value is specified as a percentage, keep it as a percentage but note the reference in the condition.
- If a parameter has no min or max, leave those fields as null.
- Preserve the exact test ordering from the Test Description.
- parameters_json MUST contain concrete numeric values — never leave it as "{}". If the test says "set power supply to 12V with 2A limit", the parameters_json must be '{"voltage": 12.0, "current_limit": 2.0}'.

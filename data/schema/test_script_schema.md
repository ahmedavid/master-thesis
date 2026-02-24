# Test Script Schema (YAML)

This document defines the YAML format for `expected_test_script.yaml` files. A test script is a structured, machine-readable description of an end-of-line electrical test sequence that a robotic tester can execute.

---

## Top-Level Structure

```yaml
test_script:
  name: "string"                    # Human-readable test name
  version: "string"                 # Script version (e.g., "1.0")
  device_under_test:
    name: "string"                  # Device model identifier
    category: "string"              # Device category

  setup:
    instruments: [...]              # Instrument declarations
    initial_conditions: [...]       # Commands to set up the DUT
    warmup:
      duration_seconds: number      # Warm-up/stabilization time

  tests: [...]                      # Ordered list of test procedures

  teardown: [...]                   # Cleanup commands after all tests
```

---

## Instruments

Each instrument is declared in the `setup.instruments` array. All instruments referenced in test steps must be declared here.

| Field | Required | Description |
|-------|----------|-------------|
| id | Yes | Unique identifier used in test steps (e.g., `dmm1`) |
| type | Yes | Instrument type (see allowed types below) |
| connection | Yes | Connection string (e.g., `GPIB::1`, `USB::0x1234`) |

**Allowed instrument types:**
- `digital_multimeter`
- `oscilloscope`
- `electronic_load`
- `power_supply`
- `signal_generator`
- `frequency_counter`
- `logic_analyzer`
- `source_measure_unit`

```yaml
instruments:
  - id: dmm1
    type: digital_multimeter
    connection: GPIB::1
  - id: eload1
    type: electronic_load
    connection: GPIB::2
  - id: psup1
    type: power_supply
    connection: GPIB::3
```

---

## Initial Conditions

Commands executed once at the start before any tests run.

```yaml
initial_conditions:
  - instrument: psup1
    command: SET_VOLTAGE
    parameters:
      voltage: 12.0
      current_limit: 2.0
  - instrument: psup1
    command: OUTPUT_ON
```

---

## Test Procedures

Each test in the `tests` array has:

| Field | Required | Description |
|-------|----------|-------------|
| id | Yes | Unique test ID (e.g., `TEST_001`) |
| name | Yes | Human-readable test name |
| description | Yes | What this test verifies |
| steps | Yes | Ordered list of actions |
| assertions | Yes | Pass/fail checks on measured values |

### Step Actions

Each step has an `action` field. There are three action types:

#### SET — Configure an instrument

```yaml
- action: SET
  instrument: eload1
  command: SET_CURRENT
  parameters:
    current: 1.0
```

#### WAIT — Pause for stabilization

```yaml
- action: WAIT
  duration_seconds: 2
```

#### MEASURE — Take a measurement and save the result

```yaml
- action: MEASURE
  instrument: dmm1
  command: MEASURE_DC_VOLTAGE
  parameters:
    range: 10.0
    resolution: 0.001
  save_as: vout_no_load
```

The `save_as` field creates a named variable that can be referenced in assertions.

**Allowed measurement commands:**
- `MEASURE_DC_VOLTAGE`
- `MEASURE_AC_VOLTAGE`
- `MEASURE_DC_CURRENT`
- `MEASURE_AC_CURRENT`
- `MEASURE_RESISTANCE`
- `MEASURE_FREQUENCY`
- `MEASURE_CAPACITANCE`
- `MEASURE_PEAK_TO_PEAK`
- `MEASURE_RMS`
- `MEASURE_DUTY_CYCLE`
- `MEASURE_RISE_TIME`
- `MEASURE_DIGITAL_STATE` (returns 0 or 1)
- `MEASURE_I2C_READ` (for I2C devices)
- `MEASURE_SPI_READ` (for SPI devices)
- `MEASURE_UART_READ` (for UART devices)

**Allowed SET commands:**
- `SET_VOLTAGE`
- `SET_CURRENT`
- `SET_RESISTANCE`
- `SET_FREQUENCY`
- `SET_DUTY_CYCLE`
- `SET_WAVEFORM`
- `OUTPUT_ON`
- `OUTPUT_OFF`
- `SET_MODE` (e.g., CC, CV, CR modes)
- `SET_RANGE`
- `SET_TRIGGER`
- `SET_DIGITAL_OUTPUT` (set high/low)
- `SEND_I2C_WRITE`
- `SEND_SPI_WRITE`
- `SEND_UART_WRITE`

---

## Assertions

Each assertion validates a measured variable against expected bounds.

| Field | Required | Description |
|-------|----------|-------------|
| variable | Yes | Name of a `save_as` variable from a MEASURE step |
| condition | Yes | Comparison type (see below) |
| min | Depends | Lower bound (required for `between`, `greater_than`) |
| max | Depends | Upper bound (required for `between`, `less_than`) |
| value | Depends | Exact value (required for `equals`) |
| unit | Yes | Expected unit of measurement |
| on_fail | Yes | Action on failure: `FAIL` or `WARN` |

**Allowed conditions:**
- `between` — min ≤ value ≤ max
- `greater_than` — value > min
- `less_than` — value < max
- `equals` — value == expected (for digital/boolean checks)

```yaml
assertions:
  - variable: vout_no_load
    condition: between
    min: 4.95
    max: 5.05
    unit: V
    on_fail: FAIL
```

---

## Teardown

Commands executed after all tests complete (pass or fail). Used to safely shut down the DUT and instruments.

```yaml
teardown:
  - instrument: eload1
    command: SET_CURRENT
    parameters:
      current: 0.0
  - instrument: eload1
    command: OUTPUT_OFF
  - instrument: psup1
    command: OUTPUT_OFF
```

---

## Complete Example Structure

```yaml
test_script:
  name: "Device XYZ EOL Test"
  version: "1.0"
  device_under_test:
    name: "XYZ-100"
    category: "Sensor"

  setup:
    instruments:
      - id: dmm1
        type: digital_multimeter
        connection: GPIB::1
    initial_conditions:
      - instrument: psup1
        command: SET_VOLTAGE
        parameters: { voltage: 5.0, current_limit: 0.5 }
      - instrument: psup1
        command: OUTPUT_ON
    warmup:
      duration_seconds: 10

  tests:
    - id: TEST_001
      name: "Test Name"
      description: "What this test verifies"
      steps:
        - action: SET
          instrument: eload1
          command: SET_CURRENT
          parameters: { current: 0.0 }
        - action: WAIT
          duration_seconds: 2
        - action: MEASURE
          instrument: dmm1
          command: MEASURE_DC_VOLTAGE
          parameters: { range: 10.0, resolution: 0.001 }
          save_as: measured_voltage
      assertions:
        - variable: measured_voltage
          condition: between
          min: 4.5
          max: 5.5
          unit: V
          on_fail: FAIL

  teardown:
    - instrument: psup1
      command: OUTPUT_OFF
```

---

## Validation Rules

1. Every `instrument` referenced in steps/initial_conditions/teardown must be declared in `setup.instruments`
2. Every `variable` in assertions must have a corresponding `save_as` in a MEASURE step of the same test
3. For `between` condition: `min` must be less than `max`
4. Test IDs must be unique across the script
5. Instrument IDs must be unique across the script
6. Every test must have at least one MEASURE step and at least one assertion
7. `save_as` variable names must be unique within a test

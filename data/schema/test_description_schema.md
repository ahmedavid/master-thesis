# Test Description Schema

This document defines the format for `test_description.md` files used in EOL (End-of-Line) electrical testing. A test description specifies what needs to be tested on a device, what equipment is required, and the exact pass/fail criteria for each test.

---

## Required Sections

### 1. Header

```markdown
# Test Description: [Device Name] End-of-Line Test
```

### 2. Device Under Test

| Field | Required | Description |
|-------|----------|-------------|
| Device | Yes | Device name and model identifier |
| Category | Yes | Device category (e.g., Power Supply, Sensor, Motor Controller) |
| Firmware Version | No | Firmware version if applicable |
| Description | Yes | One-sentence summary of device function |

```markdown
## Device Under Test
- **Device:** PSU-5V1A
- **Category:** DC Power Supply
- **Description:** Fixed 5V/1A linear voltage regulator module
```

### 3. Test Equipment Required

A bulleted list of instruments needed. Each entry should specify the instrument type and its purpose.

```markdown
## Test Equipment Required
- Digital Multimeter (DMM) — voltage and current measurements
- Electronic Load — simulate load conditions up to 2A
- DC Power Supply — provide input voltage to DUT
```

### 4. Test Conditions

| Field | Required | Description |
|-------|----------|-------------|
| Ambient Temperature | Yes | Operating temperature range for the test |
| Input Power | Yes | Power supply conditions for the DUT |
| Warm-up Time | No | Stabilization time before measurements begin |

```markdown
## Test Conditions
- **Ambient Temperature:** 25°C ± 5°C
- **Input Power:** DC 12V (from bench power supply)
- **Warm-up Time:** 30 seconds
```

### 5. Test Procedures

Each test procedure is a numbered subsection under `## Test Procedures`. Every test must include:

| Field | Required | Description |
|-------|----------|-------------|
| Description | Yes | What this test verifies |
| Setup | Yes | How to configure the DUT and instruments for this specific test |
| Measurement | Yes | What to measure, where, and with what instrument |
| Pass Criteria | Yes | Quantitative pass/fail bounds with units |
| Failure Action | Yes | What happens on failure (e.g., FAIL, WARN) |

```markdown
## Test Procedures

### Test 1: Output Voltage — No Load
- **Description:** Verify output voltage accuracy with no load connected
- **Setup:** Set input voltage to 12V, disconnect electronic load
- **Measurement:** Measure DC voltage at VOUT pin using DMM
- **Pass Criteria:** 4.95V ≤ VOUT ≤ 5.05V
- **Failure Action:** FAIL — Record measured value
```

A test description should contain **4 to 8 test procedures**.

### 6. Test Sequence Notes (Optional)

Any ordering dependencies, safety notes, or special instructions.

```markdown
## Test Sequence Notes
- Overcurrent protection test must be performed last
- Allow 5 seconds settling time between load changes
- Disconnect load before powering off DUT
```

---

## Conventions

- Use SI units throughout (V, A, Ω, °C, Hz, s)
- Express tolerances as explicit ranges (e.g., `4.95V ≤ X ≤ 5.05V`) rather than percentages where possible
- Each test should be independently understandable (no implicit references to other tests)
- Use consistent pin/signal names matching the datasheet

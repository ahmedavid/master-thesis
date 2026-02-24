# Datasheet Schema

This document defines the format for `datasheet.md` files. These are simplified device datasheets in markdown containing the information relevant to EOL electrical testing: specifications, pin configuration, electrical characteristics, and protection features.

---

## Required Sections

### 1. Header

```markdown
# [Device Name] — Datasheet
```

### 2. General Description

A brief (2–4 sentences) description of what the device does and its primary application.

```markdown
## General Description
The PSU-5V1A is a fixed-output linear voltage regulator module that converts a DC input (7–20V)
to a stable 5.00V output. It is designed for low-power embedded systems requiring up to 1A of
continuous load current.
```

### 3. Key Features

Bulleted list of the device's main features.

```markdown
## Key Features
- Fixed 5.00V output voltage
- Maximum output current: 1A continuous
- Input voltage range: 7V to 20V
- Built-in overcurrent and thermal protection
- 8-pin DIP module
```

### 4. Pin Configuration

A table listing all pins with their number, name, type, and description.

| Column | Required | Description |
|--------|----------|-------------|
| Pin | Yes | Pin number (integer) |
| Name | Yes | Pin name/label |
| Type | Yes | One of: Power, Ground, Output, Input, Control, Status, NC |
| Description | Yes | Brief description of pin function |

```markdown
## Pin Configuration
| Pin | Name | Type    | Description                    |
|-----|------|---------|--------------------------------|
| 1   | VIN  | Power   | Input voltage (7–20V DC)       |
| 2   | GND  | Ground  | Ground reference                |
| 3   | VOUT | Output  | Regulated 5V output            |
| 4   | EN   | Control | Enable pin (active high)       |
| 5   | PG   | Status  | Power-good indicator (open-drain) |
| 6   | NC   | NC      | No connection                  |
```

### 5. Absolute Maximum Ratings

A table of absolute maximum values that must never be exceeded.

| Column | Required | Description |
|--------|----------|-------------|
| Parameter | Yes | Parameter name |
| Min | No | Minimum value (use `—` if not applicable) |
| Max | Yes | Maximum value |
| Unit | Yes | SI unit |

```markdown
## Absolute Maximum Ratings
| Parameter              | Min  | Max  | Unit |
|------------------------|------|------|------|
| Input Voltage          | -0.3 | 25   | V    |
| Output Current         | —    | 1.5  | A    |
| Operating Temperature  | -40  | 85   | °C   |
| Storage Temperature    | -55  | 150  | °C   |
```

### 6. Electrical Characteristics

The most important section for testing. A table of measurable parameters under specified conditions.

| Column | Required | Description |
|--------|----------|-------------|
| Parameter | Yes | Parameter name |
| Symbol | Yes | Abbreviated symbol |
| Condition | Yes | Test condition under which the parameter is specified |
| Min | No | Minimum guaranteed value |
| Typ | No | Typical value |
| Max | No | Maximum guaranteed value |
| Unit | Yes | SI unit |

At least one of Min, Typ, or Max must be present for each row.

```markdown
## Electrical Characteristics
Conditions: VIN = 12V, TA = 25°C unless otherwise noted.

| Parameter          | Symbol | Condition          | Min  | Typ  | Max  | Unit |
|--------------------|--------|--------------------|------|------|------|------|
| Output Voltage     | VOUT   | IOUT = 0–500mA     | 4.95 | 5.00 | 5.05 | V    |
| Load Regulation    | ΔVLOAD | IOUT = 0 to 1A     | —    | 0.2  | 0.5  | %    |
| Line Regulation    | ΔVLINE | VIN = 7V to 20V    | —    | 0.1  | 0.3  | %    |
| Output Ripple      | VRIPPLE| IOUT = 1A, BW=20MHz| —    | 10   | 20   | mV   |
| Quiescent Current  | IQ     | No load            | —    | 5    | 10   | mA   |
```

### 7. Functional Description

A paragraph or two describing how the device operates internally. This section helps the LLM understand the device behavior for Knowledge Graph extraction.

```markdown
## Functional Description
The PSU-5V1A uses an internal series-pass transistor regulated by an error amplifier. The error
amplifier compares a fraction of the output voltage to an internal 1.25V reference. The EN pin
allows the output to be enabled or disabled via logic-level control. The PG pin is an open-drain
output that goes high when the output voltage is within regulation.
```

### 8. Protection Features

A bulleted list of built-in protection mechanisms with their trigger thresholds.

```markdown
## Protection Features
- **Overcurrent Protection:** Output current limited to 1.2–1.5A (foldback)
- **Thermal Shutdown:** Activates at junction temperature > 150°C, auto-recovery
- **Reverse Polarity Protection:** Withstands reverse input up to -20V
```

### 9. Application Circuit (Optional)

Description of a typical application circuit, including external component values.

```markdown
## Application Circuit
Typical application requires a 10µF input capacitor and 22µF output capacitor (both ceramic).
A 100kΩ pull-up resistor on the PG pin is recommended for power-good indication.
```

---

## Conventions

- Use SI units throughout
- Use `—` (em dash) for not-applicable table cells
- Pin types must be one of: Power, Ground, Output, Input, Control, Status, NC
- All numeric values should be realistic and physically plausible
- Electrical characteristics conditions should be explicit and testable

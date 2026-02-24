# PSU-5V1A — Datasheet

## General Description
The PSU-5V1A is a fixed-output linear voltage regulator module that converts a DC input (7–20V) to a stable 5.00V output. It is designed for powering low-power embedded systems and microcontroller boards requiring up to 1A of continuous load current. The module includes built-in overcurrent protection and thermal shutdown.

## Key Features
- Fixed 5.00V output voltage (±1% accuracy)
- Maximum output current: 1A continuous
- Input voltage range: 7V to 20V DC
- Low output ripple: 10mV typical at full load
- Built-in overcurrent and thermal protection with auto-recovery
- Enable pin for output control
- Power-good open-drain status output
- 8-pin DIP module package

## Pin Configuration
| Pin | Name | Type    | Description                              |
|-----|------|---------|------------------------------------------|
| 1   | VIN  | Power   | Input voltage (7–20V DC)                 |
| 2   | VIN  | Power   | Input voltage (connected to pin 1)       |
| 3   | GND  | Ground  | Ground reference                         |
| 4   | GND  | Ground  | Ground reference (connected to pin 3)    |
| 5   | VOUT | Output  | Regulated 5.00V output                   |
| 6   | VOUT | Output  | Regulated 5.00V output (connected to pin 5) |
| 7   | EN   | Control | Enable input (active high, internal pull-up) |
| 8   | PG   | Status  | Power-good indicator (open-drain, active high when output is in regulation) |

## Absolute Maximum Ratings
| Parameter              | Min  | Max  | Unit |
|------------------------|------|------|------|
| Input Voltage (VIN)    | -0.3 | 25   | V    |
| Output Current         | —    | 1.5  | A    |
| Enable Pin Voltage     | -0.3 | 6.0  | V    |
| Operating Temperature  | -40  | 85   | °C   |
| Storage Temperature    | -55  | 150  | °C   |
| Junction Temperature   | —    | 150  | °C   |

## Electrical Characteristics
Conditions: VIN = 12V, TA = 25°C unless otherwise noted.

| Parameter                | Symbol  | Condition                   | Min  | Typ  | Max  | Unit |
|--------------------------|---------|-----------------------------|------|------|------|------|
| Output Voltage           | VOUT    | IOUT = 0–500mA              | 4.95 | 5.00 | 5.05 | V    |
| Output Voltage (full)    | VOUT_FL | IOUT = 1A                   | 4.90 | 4.98 | 5.10 | V    |
| Line Regulation          | ΔVLINE  | VIN = 7V to 20V, IOUT = 500mA | —  | 10   | 30   | mV   |
| Load Regulation          | ΔVLOAD  | IOUT = 0 to 1A, VIN = 12V  | —    | 15   | 50   | mV   |
| Output Ripple/Noise      | VRIPPLE | IOUT = 1A, BW = 20MHz      | —    | 10   | 20   | mV   |
| Dropout Voltage          | VDO     | IOUT = 1A                   | —    | 1.5  | 2.0  | V    |
| Quiescent Current        | IQ      | No load, EN = high          | —    | 5.0  | 10   | mA   |
| Overcurrent Threshold    | IOCP    | VIN = 12V                   | 1.2  | 1.35 | 1.5  | A    |
| EN Pin Threshold (high)  | VEN_H   | —                           | 2.0  | —    | —    | V    |
| EN Pin Threshold (low)   | VEN_L   | —                           | —    | —    | 0.8  | V    |
| PG Output Low Voltage    | VPG_L   | IPG = 1mA, VOUT in regulation | —  | 0.1  | 0.4  | V    |
| Thermal Shutdown Temp    | TSD     | —                           | 140  | 150  | 160  | °C   |

## Functional Description
The PSU-5V1A uses an internal NPN series-pass transistor regulated by a high-gain error amplifier. The error amplifier compares a resistor-divided fraction of the output voltage against an internal precision 1.25V bandgap reference. The feedback loop adjusts the pass transistor's drive to maintain the output at 5.00V across load and line variations.

The EN (enable) pin controls the output through an internal logic gate. When EN is driven above 2.0V (or left floating due to the internal pull-up resistor), the regulator operates normally. When EN is pulled below 0.8V, the output is disabled and the quiescent current drops to less than 1µA.

The PG (power-good) pin is an open-drain output that pulls low when the output voltage is within approximately 95% of the nominal value. It can be used to signal downstream circuits that the supply is stable.

## Protection Features
- **Overcurrent Protection:** Foldback current limiting activates at 1.2–1.5A. When the load exceeds the OCP threshold, the output voltage folds back, reducing both voltage and current to limit power dissipation. The device automatically recovers when the overload is removed.
- **Thermal Shutdown:** Activates when the junction temperature exceeds approximately 150°C. The output is disabled until the temperature drops below the hysteresis threshold (~130°C). Auto-recovery.
- **Reverse Input Protection:** An internal diode clamps reverse input voltages, protecting the device up to -20V for brief transients.

## Application Circuit
Typical application requires:
- 10µF ceramic capacitor on VIN to GND (close to pins 1–2 and 3–4)
- 22µF ceramic capacitor on VOUT to GND (close to pins 5–6 and 3–4)
- 100kΩ pull-up resistor from PG to VOUT for power-good indication
- EN pin can be left floating for always-on operation, or driven by logic for sequenced power-up

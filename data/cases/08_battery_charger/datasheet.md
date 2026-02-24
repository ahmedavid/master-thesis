# LBC-4V2 — Datasheet

## General Description
The LBC-4V2 is a single-cell lithium-ion / lithium-polymer battery charger module featuring a complete CC/CV (Constant-Current / Constant-Voltage) charge algorithm. It accepts a 5V USB-compatible input and charges a single-cell Li-Ion or Li-Po battery to 4.20V termination voltage. The charge current is programmable via an external resistor on the PROG pin. The module provides two open-drain status outputs: CHRG (charging in progress) and DONE (charge complete).

## Key Features
- Input voltage: 4.5V to 6.0V DC (USB compatible)
- Single-cell Li-Ion/Li-Po charger (4.20V ± 1% termination voltage)
- Programmable charge current: up to 1A (1.0kohm PROG resistor = 1A)
- Automatic CC/CV charge profile
- Charge termination at 50mA (configurable)
- Two status outputs: CHRG and DONE (both open-drain, active low)
- Thermal regulation reduces charge current above 100°C die temperature
- Undervoltage lockout (UVLO) at 4.35V input
- Soft-start to limit inrush current
- 8-pin SOP package

## Pin Configuration
| Pin | Name | Type    | Description                                          |
|-----|------|---------|------------------------------------------------------|
| 1   | VIN  | Power   | Input voltage (4.5–6.0V DC)                          |
| 2   | GND  | Ground  | Ground reference                                     |
| 3   | BAT  | Output  | Battery connection (charge output)                   |
| 4   | PROG | Control | Charge current programming pin (connect resistor to GND) |
| 5   | EN   | Control | Enable input (active high, internal pull-up)         |
| 6   | CHRG | Status  | Charge-in-progress indicator (open-drain, active low)|
| 7   | DONE | Status  | Charge-complete indicator (open-drain, active low)   |
| 8   | TE   | Control | Termination enable (HIGH = enable, LOW = disable charge termination) |

## Absolute Maximum Ratings
| Parameter              | Min  | Max  | Unit |
|------------------------|------|------|------|
| Input Voltage (VIN)    | -0.3 | 7.0  | V    |
| BAT Pin Voltage        | -0.3 | 5.0  | V    |
| PROG Pin Voltage       | -0.3 | 3.0  | V    |
| EN Pin Voltage         | -0.3 | 7.0  | V    |
| Operating Temperature  | -40  | 85   | °C   |
| Storage Temperature    | -55  | 150  | °C   |
| Junction Temperature   | —    | 125  | °C   |

## Electrical Characteristics
Conditions: VIN = 5.0V, RPROG = 1.0kohm, TA = 25°C unless otherwise noted.

| Parameter                    | Symbol   | Condition                        | Min   | Typ   | Max   | Unit |
|------------------------------|----------|----------------------------------|-------|-------|-------|------|
| Quiescent Current (no bat)   | IQ       | BAT open, EN = high              | —     | 0.8   | 1.5   | mA   |
| CC Charge Current            | ICHRG    | VBAT = 3.0V, RPROG = 1.0kohm   | 0.90  | 1.00  | 1.10  | A    |
| CV Regulation Voltage        | VREG     | IBAT = 50–500mA                 | 4.179 | 4.200 | 4.221 | V    |
| Termination Current          | ITERM    | CV mode, charge termination      | 35    | 50    | 65    | mA   |
| Input UVLO Threshold         | VUVLO    | VIN falling                      | 4.10  | 4.35  | 4.50  | V    |
| Input UVLO Hysteresis        | VUVLO_HY | —                                | —     | 150   | —     | mV   |
| CHRG Pin Low Voltage         | VCHRG_L  | Charging active, ICHRG = 5mA    | —     | 0.1   | 0.4   | V    |
| DONE Pin Low Voltage         | VDONE_L  | Charge complete, IDONE = 5mA    | —     | 0.1   | 0.4   | V    |
| CHRG/DONE Leakage Current    | ILEAK    | Pin high (inactive), V = 5V     | —     | 0.01  | 1.0   | uA   |
| EN Pin Threshold (high)      | VEN_H    | —                                | 1.5   | —     | —     | V    |
| EN Pin Threshold (low)       | VEN_L    | —                                | —     | —     | 0.6   | V    |
| Thermal Regulation Threshold | TREG     | Die temperature                  | 90    | 100   | 110   | °C   |
| Soft-Start Time              | tSS      | From EN high to full ICHRG       | —     | 10    | 20    | ms   |
| PROG Pin Voltage             | VPROG    | During CC charging               | —     | 1.00  | —     | V    |

## Functional Description
The LBC-4V2 implements a standard CC/CV lithium battery charging algorithm. When a depleted battery is connected and the input voltage is above the UVLO threshold, charging begins in constant-current (CC) mode. The charge current is set by the PROG resistor: ICHRG = 1000V / RPROG. With a 1.0kohm resistor, the charge current is 1.00A.

As the battery voltage rises toward 4.20V, the charger transitions to constant-voltage (CV) mode. In CV mode, the output voltage is clamped at 4.200V ± 1% while the charge current gradually decreases as the battery reaches full charge.

When the charge current in CV mode falls below the termination threshold (50mA typical), the charger detects end-of-charge and enters the done state. The DONE pin is pulled low and the CHRG pin goes high-impedance (pulled high by external resistor).

If the battery voltage subsequently drops below a recharge threshold (approximately 4.05V), the charger automatically restarts a new charge cycle.

The EN pin controls the charger operation. When EN is high (or floating via internal pull-up), the charger operates normally. When EN is pulled below 0.6V, charging is suspended and the quiescent current drops to less than 10µA.

The thermal regulation loop monitors the die temperature and reduces the charge current if the temperature exceeds approximately 100°C, preventing thermal damage during high ambient temperature or poor thermal conditions.

## Protection Features
- **Input Undervoltage Lockout (UVLO):** Charging is disabled when VIN drops below 4.10–4.50V, preventing unreliable operation with a low-voltage source. Charging resumes when VIN rises above VUVLO + 150mV hysteresis.
- **Thermal Regulation:** If die temperature exceeds approximately 100°C, the charge current is progressively reduced to maintain safe operation. Does not latch — current recovers as temperature drops.
- **Soft-Start:** Charge current ramps from zero to full ICHRG over approximately 10ms to limit input inrush current at connection.
- **BAT Short-Circuit:** If the BAT pin is shorted to GND, the charger limits output current to ICHRG (no additional damage).
- **Reverse Current Blocking:** An internal MOSFET prevents battery current from flowing back to VIN when the input is disconnected.

## Application Circuit
Typical application requires:
- 4.7µF ceramic capacitor on VIN to GND (close to pins 1 and 2)
- 4.7µF ceramic capacitor on BAT to GND (close to pins 3 and 2)
- 1.0kohm resistor from PROG (pin 4) to GND for 1A charge current
- 100kohm pull-up resistors from CHRG and DONE to VIN for status indication
- TE pin connected to VIN for normal charge termination (or to GND to disable termination)
- EN pin left floating for always-on operation, or driven by GPIO for power management

# BLDC-MC200 — Datasheet

## General Description
The BLDC-MC200 is a 3-phase brushless DC motor controller module designed to drive small BLDC motors up to 200W continuous output power. It integrates six N-channel MOSFETs configured as three half-bridge drivers for the U, V, and W motor phases. The module accepts Hall sensor feedback for rotor position sensing and commutation, and provides speed control via an analog voltage input (0–5V) or an external PWM signal. Built-in protection features include overcurrent limiting, overtemperature shutdown, and undervoltage lockout (UVLO).

## Key Features
- 3-phase MOSFET half-bridge output stage (integrated gate drivers)
- Supply voltage range: 12V to 24V DC
- Continuous output current: 8A per phase (10A peak)
- PWM switching frequency: 20kHz typical
- Speed control via 0–5V analog input or external PWM input
- Hall sensor inputs (HALL_A, HALL_B, HALL_C) for 6-step commutation
- Tachometer output: open-drain, frequency proportional to motor speed
- Fault status output: open-drain, active low on fault condition
- Overcurrent protection: 10A threshold with auto-recovery
- Undervoltage lockout: 10.5V (shutdown), 11.5V (recovery)
- Overtemperature shutdown at 150°C junction temperature
- 16-pin power module package

## Pin Configuration
| Pin | Name    | Type    | Description                                              |
|-----|---------|---------|----------------------------------------------------------|
| 1   | VCC     | Power   | Main supply voltage (12–24V DC)                          |
| 2   | VCC     | Power   | Main supply voltage (connected to pin 1)                 |
| 3   | GND     | Ground  | Power ground reference                                   |
| 4   | GND     | Ground  | Power ground reference (connected to pin 3)              |
| 5   | U_OUT   | Output  | Phase U motor output                                     |
| 6   | V_OUT   | Output  | Phase V motor output                                     |
| 7   | W_OUT   | Output  | Phase W motor output                                     |
| 8   | HALL_A  | Input   | Hall sensor A input (5V logic, internal pull-up)         |
| 9   | HALL_B  | Input   | Hall sensor B input (5V logic, internal pull-up)         |
| 10  | HALL_C  | Input   | Hall sensor C input (5V logic, internal pull-up)         |
| 11  | SPEED   | Input   | Analog speed command input (0–5V maps to 0–100% duty)   |
| 12  | PWM_IN  | Input   | External PWM speed input (5V logic, overrides SPEED pin when active) |
| 13  | EN      | Control | Enable input (active high, internal pull-down)           |
| 14  | FAULT   | Status  | Fault status output (open-drain, active low on fault)    |
| 15  | TACHO   | Output  | Tachometer output (open-drain, one pulse per electrical revolution) |
| 16  | SGND    | Ground  | Signal ground reference                                  |

## Absolute Maximum Ratings
| Parameter                  | Min  | Max  | Unit |
|----------------------------|------|------|------|
| Supply Voltage (VCC)       | -0.3 | 28   | V    |
| Phase Output Current       | —    | 15   | A    |
| SPEED Input Voltage        | -0.3 | 5.5  | V    |
| Hall Sensor Input Voltage  | -0.3 | 5.5  | V    |
| EN Pin Voltage             | -0.3 | 5.5  | V    |
| Operating Temperature      | -40  | 105  | °C   |
| Storage Temperature        | -55  | 150  | °C   |
| Junction Temperature       | —    | 150  | °C   |

## Electrical Characteristics
Conditions: VCC = 24V, TA = 25°C unless otherwise noted.

| Parameter                     | Symbol   | Condition                              | Min   | Typ   | Max   | Unit  |
|-------------------------------|----------|----------------------------------------|-------|-------|-------|-------|
| Quiescent Current             | IQ       | EN = high, no motor load, SPEED = 0V  | 15    | 30    | 50    | mA    |
| PWM Switching Frequency       | fPWM     | SPEED = 2.5V                           | 18    | 20    | 22    | kHz   |
| Duty Cycle at 1.0V Input      | DC_1V    | SPEED = 1.0V, VCC = 24V               | 15    | 20    | 25    | %     |
| Duty Cycle at 2.5V Input      | DC_2V5   | SPEED = 2.5V, VCC = 24V               | 45    | 50    | 55    | %     |
| Duty Cycle at 4.0V Input      | DC_4V    | SPEED = 4.0V, VCC = 24V               | 75    | 80    | 85    | %     |
| Overcurrent Trip Threshold    | IOCP     | Per phase, VCC = 24V                  | 9.0   | 10.0  | 10.5  | A     |
| Overcurrent Response Time     | tOCP     | From trip to output disable            | —     | 5     | 10    | us    |
| UVLO Shutdown Threshold       | VUVLO_SD | VCC falling                            | 10.0  | 10.5  | 11.0  | V     |
| UVLO Recovery Threshold       | VUVLO_RC | VCC rising                             | 11.0  | 11.5  | 12.0  | V     |
| UVLO Hysteresis               | VUVLO_HY | —                                      | 0.5   | 1.0   | 1.5   | V     |
| Tachometer Output Frequency   | fTACHO   | 3000 RPM, 4-pole motor                | 90    | 100   | 110   | Hz    |
| FAULT Pin Low Voltage         | VFLT_L   | Fault active, IFAULT = 1mA            | —     | 0.2   | 0.8   | V     |
| FAULT Pin Leakage (no fault)  | IFLT_LK  | No fault, VFAULT = 5V                 | —     | 0.01  | 1.0   | uA    |
| EN Pin Threshold (high)       | VEN_H    | —                                      | 2.0   | —     | —     | V     |
| EN Pin Threshold (low)        | VEN_L    | —                                      | —     | —     | 0.8   | V     |
| High-Side MOSFET RDS(on)      | RDS_H    | ID = 8A, VGS = 10V                    | —     | 18    | 25    | mohm  |
| Low-Side MOSFET RDS(on)       | RDS_L    | ID = 8A, VGS = 10V                    | —     | 15    | 22    | mohm  |
| Thermal Shutdown Temp         | TSD      | Junction temperature                   | 140   | 150   | 160   | °C    |

## Functional Description
The BLDC-MC200 implements a standard 6-step (trapezoidal) commutation scheme for driving 3-phase BLDC motors. Three Hall effect sensor inputs (HALL_A, HALL_B, HALL_C) provide rotor position feedback. The internal commutation logic decodes the 6 valid Hall sensor states and drives the appropriate high-side and low-side MOSFETs to energize the correct motor phases in sequence.

The motor speed is controlled by varying the PWM duty cycle applied to the active phase. The SPEED pin accepts a 0–5V analog voltage that is linearly mapped to 0–100% duty cycle. Alternatively, an external PWM signal can be applied to the PWM_IN pin, which overrides the analog input when a valid PWM signal is detected. The internal PWM generator operates at a fixed switching frequency of approximately 20kHz, which is above the audible range to minimize motor noise.

The EN (enable) pin controls the output stage. When EN is driven above 2.0V, the output stage is enabled and commutation begins once valid Hall sensor signals are detected. When EN is pulled below 0.8V (or left floating due to the internal pull-down), all output MOSFETs are turned off and the motor coasts to a stop.

The TACHO output is an open-drain pin that generates one pulse per electrical revolution of the motor. For a 4-pole motor, the tachometer frequency in Hz equals RPM/60 multiplied by the number of pole pairs (2), giving 100Hz at 3000 RPM. An external pull-up resistor (4.7kohm to 5V) is required.

The FAULT output is an open-drain active-low signal. It is pulled low when any fault condition is detected (overcurrent, overtemperature, or undervoltage lockout). The FAULT pin returns high (via external pull-up) when the fault condition clears and the controller auto-recovers. An external pull-up resistor (10kohm to 5V) is required.

## Protection Features
- **Overcurrent Protection:** Each phase output is monitored by a low-side current sense resistor. When the instantaneous phase current exceeds 9.0–10.5A, the controller disables all output MOSFETs within 10us and asserts the FAULT pin. The controller auto-recovers after approximately 100ms if the overcurrent condition has been removed.
- **Overtemperature Shutdown:** An internal temperature sensor monitors the MOSFET junction temperature. If it exceeds approximately 150°C, all outputs are disabled and the FAULT pin is asserted. Auto-recovery occurs when the temperature drops below approximately 130°C (20°C hysteresis).
- **Undervoltage Lockout (UVLO):** If VCC drops below 10.0–11.0V, the controller shuts down all outputs to prevent erratic operation at insufficient gate drive voltage. The FAULT pin is asserted. Normal operation resumes when VCC rises above 11.0–12.0V (approximately 1V hysteresis).
- **Shoot-through Prevention:** Dead-time insertion (typically 500ns) prevents simultaneous conduction of high-side and low-side MOSFETs in the same half-bridge leg.

## Application Circuit
Typical application requires:
- 470uF electrolytic capacitor plus 100nF ceramic capacitor on VCC to GND (close to pins 1–2 and 3–4) for bulk and high-frequency decoupling
- 4.7kohm pull-up resistor from TACHO to 5V logic supply for tachometer output
- 10kohm pull-up resistor from FAULT to 5V logic supply for fault status reading
- Motor phase wires connected directly to U_OUT, V_OUT, W_OUT
- Hall sensor outputs connected to HALL_A, HALL_B, HALL_C with 100nF decoupling capacitors to SGND
- Analog speed command (0–5V from potentiometer or DAC) connected to SPEED pin
- EN pin driven by microcontroller GPIO or connected to VCC via 10kohm resistor for always-on operation

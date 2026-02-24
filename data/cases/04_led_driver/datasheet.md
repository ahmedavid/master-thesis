# LED-DRV350 -- Datasheet

## General Description
The LED-DRV350 is a high-efficiency buck (step-down) constant-current LED driver module designed for driving high-power LED strings at a fixed 350mA output current. It accepts a wide DC input range of 8V to 36V and can drive LED strings with a total forward voltage of up to 30V. The module supports both PWM and analog dimming inputs for brightness control, and includes built-in open-circuit and over-temperature protection.

## Key Features
- Constant-current output: 350mA (+/-3% accuracy)
- Wide input voltage range: 8V to 36V DC
- Output voltage compliance: up to 30V (for series LED strings)
- High efficiency: up to 95% at typical operating conditions
- PWM dimming input: 200Hz to 20kHz, 0-100% duty cycle
- Analog dimming input: 0V to 2.5V maps linearly to 0-100% brightness
- Enable pin for output on/off control
- Open-LED and short-LED protection
- Thermal shutdown with auto-recovery
- 10-pin SOP module package

## Pin Configuration
| Pin | Name   | Type    | Description                                           |
|-----|--------|---------|-------------------------------------------------------|
| 1   | VIN    | Power   | Input voltage (8-36V DC)                              |
| 2   | VIN    | Power   | Input voltage (connected to pin 1)                    |
| 3   | GND    | Ground  | Power ground reference                                |
| 4   | GND    | Ground  | Power ground reference (connected to pin 3)           |
| 5   | LED+   | Output  | LED string anode connection (switch node output)      |
| 6   | LED-   | Output  | LED string cathode / current sense return             |
| 7   | EN     | Control | Enable input (active high, internal 100k pull-down)   |
| 8   | PWMDIM | Control | PWM dimming input (3.3V/5V logic, internal pull-up)   |
| 9   | ADIM   | Input   | Analog dimming input (0-2.5V)                         |
| 10  | FAULT  | Status  | Fault indicator (open-drain, active low on fault)     |

## Absolute Maximum Ratings
| Parameter                  | Min  | Max  | Unit |
|----------------------------|------|------|------|
| Input Voltage (VIN)        | -0.3 | 40   | V    |
| LED Output Voltage (LED+)  | -0.3 | 36   | V    |
| EN Pin Voltage             | -0.3 | 6.0  | V    |
| PWMDIM Pin Voltage         | -0.3 | 6.0  | V    |
| ADIM Pin Voltage           | -0.3 | 3.3  | V    |
| Continuous Output Current  | --   | 500  | mA   |
| Operating Temperature      | -40  | 85   | °C   |
| Storage Temperature        | -55  | 150  | °C   |
| Junction Temperature       | --   | 150  | °C   |

## Electrical Characteristics
Conditions: VIN = 24V, VLED = 12V (4 LEDs in series), TA = 25°C unless otherwise noted.

| Parameter                    | Symbol   | Condition                              | Min    | Typ    | Max    | Unit |
|------------------------------|----------|----------------------------------------|--------|--------|--------|------|
| Output Current               | IOUT     | ADIM = 2.5V, PWMDIM = 100%            | 339.5  | 350.0  | 360.5  | mA   |
| Output Current Accuracy      | IOUT_ACC | ADIM = 2.5V, PWMDIM = 100%            | --     | +/-1.5 | +/-3.0 | %    |
| Output Current Ripple        | IRIPPLE  | ADIM = 2.5V, PWMDIM = 100%, BW = 10MHz| --     | 8      | 20     | mA   |
| Output Voltage Compliance    | VOUT_MAX | Open LED condition                     | --     | 31     | 33     | V    |
| Input Voltage Range          | VIN      | Operating                              | 8.0    | --     | 36.0   | V    |
| Quiescent Current            | IQ       | EN = high, no LED load                 | --     | 3.0    | 5.0    | mA   |
| Shutdown Current             | ISHDN    | EN = low                               | --     | 5      | 15     | uA   |
| Efficiency                   | EFF      | VIN = 24V, VLED = 12V, IOUT = 350mA   | 88     | 92     | --     | %    |
| Input Current (nominal)      | IIN      | VIN = 24V, VLED = 12V, IOUT = 350mA   | --     | 190    | 250    | mA   |
| Switching Frequency          | FSW      | --                                     | 400    | 500    | 600    | kHz  |
| PWM Dimming Frequency Range  | FPWM     | PWMDIM pin                             | 200    | --     | 20000  | Hz   |
| PWM Dimming Ratio            | DPWM     | IOUT_AVG / IOUT_FULL at 50% duty       | 45     | 50     | 55     | %    |
| Analog Dimming Range         | VADIM    | Linear control range                   | 0      | --     | 2.5    | V    |
| Analog Dimming Ratio         | DADIM    | IOUT / IOUT_FULL at ADIM = 1.25V      | 45     | 50     | 55     | %    |
| EN Pin Threshold (high)      | VEN_H    | Output enabled                         | 2.0    | --     | --     | V    |
| EN Pin Threshold (low)       | VEN_L    | Output disabled                        | --     | --     | 0.8    | V    |
| PWMDIM High Threshold        | VPWM_H   | Recognized as logic high               | 2.0    | --     | --     | V    |
| PWMDIM Low Threshold         | VPWM_L   | Recognized as logic low                | --     | --     | 0.8    | V    |
| FAULT Output Low Voltage     | VF_L     | IF = 1mA, fault active                 | --     | 0.1    | 0.4    | V    |
| Thermal Shutdown Temp        | TSD      | --                                     | 145    | 155    | 165    | °C   |
| PWM Frequency Passthrough    | FPASS    | 1kHz input, measure output modulation  | 950    | 1000   | 1050   | Hz   |

## Functional Description
The LED-DRV350 employs a fixed-frequency peak-current-mode buck converter topology to regulate the current through a series-connected LED string at 350mA. An internal high-side N-channel MOSFET switches at approximately 500kHz, and a precision current sense resistor in the LED return path provides feedback to the current regulation loop. The error amplifier compares the voltage across the sense resistor to an internal 350mA-equivalent reference.

The EN (enable) pin controls the driver output. When EN is driven above 2.0V, the converter begins soft-start and ramps the output current to the regulated 350mA within approximately 2ms. When EN is pulled below 0.8V (or left floating due to the internal 100k pull-down), the driver enters shutdown mode and quiescent current drops below 15uA.

PWM dimming is implemented by gating the output MOSFET on and off at the PWMDIM input frequency. When PWMDIM is driven low, the output current is interrupted; when driven high, current regulation resumes. This produces an average LED current proportional to the duty cycle, preserving LED color temperature since the instantaneous current remains at 350mA during on-time. The PWMDIM input accepts frequencies from 200Hz to 20kHz.

Analog dimming is implemented by scaling the internal current reference proportionally to the voltage on the ADIM pin. At ADIM = 2.5V, the output current is 350mA (full brightness). At ADIM = 0V, the output current is zero. The relationship is linear between these endpoints. When both dimming inputs are active, the resulting brightness is the product of both dimming ratios.

## Protection Features
- **Open-LED Protection:** If the LED string is disconnected or open-circuited, the output voltage is clamped to approximately 31-33V by an internal overvoltage clamp. The FAULT pin is driven low to indicate the fault. The driver automatically recovers when the LED string is reconnected.
- **Short-LED Protection:** If the LED output is shorted, the driver limits the output current to 350mA (the same regulated value). The driver operates safely but at reduced efficiency. No fault is flagged since current regulation is maintained.
- **Thermal Shutdown:** Activates when the junction temperature exceeds approximately 155°C. The output is disabled until the temperature drops below the hysteresis threshold (~135°C). Auto-recovery. FAULT pin asserts low during thermal shutdown.
- **Input Undervoltage Lockout (UVLO):** The driver will not start if VIN is below 7.5V and will shut down if VIN drops below 7.0V during operation.

## Application Circuit
Typical application requires:
- 10uF/50V ceramic capacitor on VIN to GND (close to pins 1-2 and 3-4)
- 22uH shielded inductor between switch node and LED+ (rated for 500mA minimum)
- Schottky diode (1A/40V) from GND to switch node for freewheeling
- 1uF ceramic capacitor across LED string output for EMI filtering (optional)
- 100k pull-up resistor from FAULT to VIN for fault indication (open-drain output)
- PWMDIM pin may be left floating (internal pull-up defaults to 100% brightness)
- ADIM pin should be connected to a 2.5V reference or DAC output; leave unconnected pins floating only if unused (internal default is 2.5V via internal pull-up)
- EN pin has an internal 100k pull-down; drive high with logic or connect to VIN through a resistor for always-on operation

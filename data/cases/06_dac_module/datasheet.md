# DAC12-V5 — Datasheet

## General Description
The DAC12-V5 is a single-channel, 12-bit digital-to-analog converter module with an SPI serial interface. It converts a 12-bit digital code (0–4095) to an analog output voltage spanning 0V to 4.096V using a precision internal voltage reference. The output is buffered by a rail-to-rail op-amp capable of driving loads down to 2kohm. The module operates from a single 5V supply and is intended for industrial control, instrumentation, and test equipment applications requiring monotonic, low-glitch analog outputs.

## Key Features
- 12-bit resolution (1.0mV/LSB with 4.096V reference)
- Internal precision 4.096V voltage reference (0.05% accuracy)
- Buffered rail-to-rail output: 0V to 4.095V
- SPI interface up to 20MHz clock rate
- LDAC pin for synchronized output update
- Single 5V supply operation (analog and digital on same rail)
- Low power: 1.5mA typical supply current
- DNL: +/-0.5 LSB typical, INL: +/-1.0 LSB typical
- Output settling time: 7us typical to 0.5 LSB accuracy
- 10-pin SOIC module package

## Pin Configuration
| Pin | Name  | Type    | Description                                              |
|-----|-------|---------|----------------------------------------------------------|
| 1   | VDD   | Power   | Positive supply voltage (4.5V to 5.5V)                   |
| 2   | GND   | Ground  | Ground reference                                         |
| 3   | VOUT  | Output  | Analog voltage output (0V to 4.095V)                     |
| 4   | SCLK  | Input   | SPI serial clock (up to 20MHz)                           |
| 5   | MOSI  | Input   | SPI serial data input (MSB first)                        |
| 6   | CS    | Input   | SPI chip select (active low)                             |
| 7   | LDAC  | Input   | Load DAC — transfers input register to DAC register (active low, edge-triggered) |
| 8   | CLR   | Input   | Asynchronous clear — sets output to zero-scale (active low, internal pull-up) |
| 9   | GND   | Ground  | Ground reference (connected to pin 2)                    |
| 10  | VDD   | Power   | Positive supply voltage (connected to pin 1)             |

## Absolute Maximum Ratings
| Parameter                 | Min   | Max   | Unit |
|---------------------------|-------|-------|------|
| Supply Voltage (VDD)      | -0.3  | 6.5   | V    |
| Digital Input Voltage      | -0.3  | VDD+0.3 | V |
| Output Short-Circuit Duration | —  | Indefinite | — |
| Operating Temperature      | -40   | 105   | deg C |
| Storage Temperature        | -65   | 150   | deg C |
| ESD Rating (HBM)          | —     | 4000  | V    |

## Electrical Characteristics
Conditions: VDD = 5.0V, TA = 25 deg C, RL = open (no load) unless otherwise noted.

| Parameter                   | Symbol  | Condition                        | Min    | Typ    | Max    | Unit  |
|-----------------------------|---------|----------------------------------|--------|--------|--------|-------|
| Supply Voltage              | VDD     | —                                | 4.5    | 5.0    | 5.5    | V     |
| Supply Current (idle)       | IDD_Q   | No code written, output at POR default | 0.5 | 1.5    | 3.0    | mA    |
| Supply Current (active)     | IDD_A   | Mid-scale output, no load        | 0.8    | 2.0    | 4.0    | mA    |
| Internal Reference Voltage  | VREF    | —                                | 4.090  | 4.096  | 4.102  | V     |
| Zero-Scale Output Voltage   | VZERO   | Code = 0x000                     | -0.005 | 0.001  | 0.010  | V     |
| Full-Scale Output Voltage   | VFS     | Code = 0xFFF                     | 4.085  | 4.095  | 4.105  | V     |
| Output Voltage Accuracy     | VACC    | Any code, no load                | —      | +/-1.0 | +/-5.0 | LSB   |
| Differential Nonlinearity   | DNL     | Monotonic guaranteed             | -0.5   | +/-0.25| 0.5    | LSB   |
| Integral Nonlinearity       | INL     | —                                | -1.5   | +/-0.5 | 1.5    | LSB   |
| Output Load Regulation      | dVLOAD  | RL = 2kohm, mid-scale            | —      | 2      | 10     | mV    |
| Output Impedance            | ZOUT    | DC, buffered                     | —      | 0.5    | 1.0    | ohm   |
| Settling Time               | tSETTLE | 0 to full-scale step, to 0.5 LSB| —      | 7      | 12     | us    |
| Slew Rate                   | SR      | —                                | —      | 1.5    | —      | V/us  |
| Output Noise Density        | eN      | 1kHz, mid-scale                  | —      | 15     | —      | nV/rtHz |
| SPI Clock Frequency         | fSCLK   | —                                | 0      | —      | 20     | MHz   |
| CS to SCLK Setup Time       | tCSS    | —                                | 10     | —      | —      | ns    |
| SCLK Pulse Width High       | tCH     | —                                | 25     | —      | —      | ns    |
| SCLK Pulse Width Low        | tCL     | —                                | 25     | —      | —      | ns    |
| LDAC Pulse Width Low         | tLDACW  | —                                | 20     | —      | —      | ns    |
| Digital Input High Voltage   | VIH     | —                                | 2.4    | —      | —      | V     |
| Digital Input Low Voltage    | VIL     | —                                | —      | —      | 0.8    | V     |
| Power-On Reset Output       | VPOR    | After VDD ramp, no SPI write     | —      | 0      | 0.010  | V     |

## Functional Description
The DAC12-V5 receives a 12-bit data word via its SPI interface and converts it to an analog output voltage. The transfer function is:

VOUT = (CODE / 4096) x VREF

where CODE is the 12-bit input value (0 to 4095) and VREF is the internal 4.096V reference. This yields an ideal LSB size of 1.0mV and a full-scale output of 4.095V (code 0xFFF = 4095/4096 x 4.096V).

The SPI interface accepts a 16-bit word: the upper 4 bits are control/configuration, and the lower 12 bits are the DAC data. Data is clocked in MSB-first on the rising edge of SCLK while CS is held low. When CS returns high, the data is latched into the input register.

The LDAC pin controls when the input register contents are transferred to the DAC output register. When LDAC is pulsed low, the DAC register updates and the output changes. If LDAC is tied permanently low, the output updates immediately on every SPI write.

The CLR pin provides an asynchronous hardware clear. When CLR is driven low, the DAC register is reset to 0x000 and the output goes to zero-scale regardless of the SPI state. CLR has an internal pull-up resistor and can be left unconnected for normal operation.

The output buffer is a low-noise, rail-to-rail operational amplifier that can source and sink current. It can drive resistive loads down to 2kohm to ground. For capacitive loads greater than 1nF, a series isolation resistor of 50-100 ohm is recommended.

## Protection Features
- **Output Short-Circuit Protection:** The output buffer includes current limiting that restricts output current to approximately 25mA during a short-circuit condition. The device can sustain an indefinite short to ground or VDD without damage.
- **Power-On Reset (POR):** On power-up, the DAC register is cleared to 0x000 and the output is driven to near 0V. This ensures a known state before software initialization.
- **ESD Protection:** All pins are protected against electrostatic discharge up to 4kV HBM (Human Body Model).
- **Input Clamp Diodes:** All digital inputs have internal clamp diodes to VDD and GND for overvoltage protection.

## Application Circuit
Typical application requires:
- 10uF ceramic capacitor on VDD to GND (close to pins 1 and 2)
- 100nF ceramic capacitor on VDD to GND (close to pins 10 and 9)
- VOUT connected directly to load; for capacitive loads > 1nF, add 100 ohm series resistor
- SPI signals (SCLK, MOSI, CS) connected to host microcontroller; keep traces short for high-speed operation
- LDAC connected to a GPIO for synchronized updates, or tied to GND for immediate update mode
- CLR left floating (internal pull-up) or connected to a GPIO for hardware reset capability

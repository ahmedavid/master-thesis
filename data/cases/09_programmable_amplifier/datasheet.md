# PGA-8X — Datasheet

## General Description
The PGA-8X is a programmable gain amplifier module designed for signal conditioning in data acquisition systems. It provides four digitally selectable gain settings (x1, x2, x4, x8) controlled via two logic-level pins (G0, G1). The module accepts a single-ended analog input and produces a single-ended output, operating from a dual ±5V supply. A hardware shutdown pin reduces power consumption to less than 10µA for battery-powered applications.

## Key Features
- Digitally selectable gain: x1, x2, x4, x8
- Dual supply operation: ±5V
- Input range: ±2.5V (at gain x1)
- Output swing: ±4.5V (rail-to-rail minus 0.5V)
- Low gain error: ±0.5% typical, ±1.0% maximum
- Low output offset: ±1.5mV typical (referred to input)
- Bandwidth: 2MHz at gain x1
- Low noise: 15 nV/√Hz at gain x8
- Shutdown mode: < 10µA supply current
- 10-pin DIP module

## Pin Configuration
| Pin | Name | Type    | Description                                    |
|-----|------|---------|------------------------------------------------|
| 1   | VIN+ | Input   | Non-inverting analog input                     |
| 2   | VIN- | Input   | Inverting analog input (connect to GND for single-ended) |
| 3   | VOUT | Output  | Amplifier output                               |
| 4   | V+   | Power   | Positive supply (+5V)                          |
| 5   | V-   | Power   | Negative supply (-5V)                          |
| 6   | GND  | Ground  | Ground reference (analog ground)               |
| 7   | G0   | Control | Gain select bit 0 (LSB), 5V logic compatible  |
| 8   | G1   | Control | Gain select bit 1 (MSB), 5V logic compatible  |
| 9   | SHDN | Control | Shutdown (active low: LOW = shutdown, HIGH = active) |
| 10  | NC   | NC      | No connection                                  |

## Absolute Maximum Ratings
| Parameter              | Min  | Max  | Unit |
|------------------------|------|------|------|
| Positive Supply (V+)   | —    | 6.0  | V    |
| Negative Supply (V-)   | -6.0 | —    | V    |
| Input Voltage (VIN)    | V- - 0.3 | V+ + 0.3 | V |
| Digital Pin Voltage     | -0.3 | V+ + 0.3 | V |
| Output Short Duration   | —    | continuous | — |
| Operating Temperature  | -40  | 85   | °C   |
| Storage Temperature    | -55  | 150  | °C   |

## Electrical Characteristics
Conditions: V+ = +5V, V- = -5V, TA = 25°C, VIN- = GND unless otherwise noted.

| Parameter                  | Symbol   | Condition            | Min    | Typ    | Max    | Unit     |
|----------------------------|----------|----------------------|--------|--------|--------|----------|
| Supply Current (active)    | IQ       | No signal, gain x1   | 3.0    | 5.0    | 8.0    | mA       |
| Shutdown Current           | ISHDN    | SHDN = low           | —      | 1.0    | 10     | µA       |
| Gain Error (x1)            | GE_1     | VIN = 1.000V         | -1.0   | ±0.3   | 1.0    | %        |
| Gain Error (x2)            | GE_2     | VIN = 1.000V         | -1.0   | ±0.4   | 1.0    | %        |
| Gain Error (x4)            | GE_4     | VIN = 0.500V         | -1.0   | ±0.4   | 1.0    | %        |
| Gain Error (x8)            | GE_8     | VIN = 0.250V         | -1.0   | ±0.5   | 1.0    | %        |
| Output Offset Voltage      | VOS      | VIN = 0V, gain x8    | -10    | ±1.5   | 10     | mV       |
| Input Offset Voltage       | VIO      | Gain x1              | —      | ±0.2   | ±1.0   | mV       |
| Output Swing Positive      | VOH      | RL = 2kohm           | 4.2    | 4.5    | —      | V        |
| Output Swing Negative      | VOL      | RL = 2kohm           | —      | -4.5   | -4.2   | V        |
| Bandwidth (x1)             | BW_1     | -3dB, VOUT = 0.1Vpp  | 1.5    | 2.0    | —      | MHz      |
| Bandwidth (x8)             | BW_8     | -3dB, VOUT = 0.1Vpp  | 200    | 300    | —      | kHz      |
| Input Noise Density        | en       | f = 1kHz, gain x8    | —      | 15     | 25     | nV/√Hz   |
| Gain Select Threshold High | VGH      | G0, G1 pins          | 2.0    | —      | —      | V        |
| Gain Select Threshold Low  | VGL      | G0, G1 pins          | —      | —      | 0.8    | V        |
| SHDN Threshold Low         | VSDL     | Shutdown activates    | —      | —      | 0.8    | V        |
| SHDN Threshold High        | VSDH     | Active operation      | 2.0    | —      | —      | V        |
| Gain Switching Time         | tGS      | Between any settings  | —      | 1      | 5      | µs       |

## Functional Description
The PGA-8X uses a resistor-ladder feedback network with analog switches to implement the four gain settings. The core amplifier is a low-noise, wide-bandwidth operational amplifier with a gain-bandwidth product of approximately 16MHz. The gain is set by selecting different feedback taps via the G0 and G1 digital control pins:

| G1 | G0 | Gain |
|----|-----|------|
| 0  | 0   | x1   |
| 0  | 1   | x2   |
| 1  | 0   | x4   |
| 1  | 1   | x8   |

The resistor network uses thin-film laser-trimmed resistors for high gain accuracy and low temperature drift. The analog switches are implemented with complementary MOSFET transmission gates to maintain low on-resistance across the signal range.

The SHDN pin, when driven low, disconnects the amplifier from the supply rails and puts all internal circuits in a low-power state. The output goes to a high-impedance state during shutdown. When SHDN returns high, the amplifier resumes normal operation within approximately 10µs.

The module operates from a dual ±5V supply, providing an output swing of approximately ±4.5V into a 2kohm load. The input common-mode range is ±2.5V at gain x1.

## Protection Features
- **Output Short-Circuit Protection:** The output can be shorted to any voltage within the supply rails continuously without damage. The output current is internally limited to approximately 30mA.
- **ESD Protection:** All pins have internal ESD protection diodes to the supply rails (±2kV HBM).
- **Input Overvoltage:** Input diode clamps to V+ and V- protect against input voltages exceeding the supply rails by up to 300mV.

## Application Circuit
Typical application requires:
- 100nF ceramic decoupling capacitors from V+ to GND and V- to GND (close to pins 4–6 and 5–6)
- 10µF electrolytic capacitors on V+ and V- for bulk decoupling
- VIN- (pin 2) connected to GND for single-ended operation
- G0, G1 driven by microcontroller GPIO or tied to VCC/GND for fixed gain
- SHDN pin connected to V+ via 10kohm resistor for always-on operation

# TMP-NTC10K — Datasheet

## General Description
The TMP-NTC10K is a temperature sensor module based on a 10kΩ NTC (Negative Temperature Coefficient) thermistor with a B-constant of 3950K. The module includes signal conditioning circuitry that converts the thermistor resistance to a linear analog voltage output (0–5V) proportional to the measured temperature range (-20°C to 120°C). An external thermistor can be substituted via dedicated pins for calibration or extended-range applications.

## Key Features
- 10kΩ NTC thermistor (B = 3950K, ±1% tolerance at 25°C)
- Analog voltage output: 0V to 5V proportional to -20°C to 120°C
- Supply voltage: 5.0V DC (±5%)
- Accuracy: ±2°C over 0–80°C range
- External thermistor input pins for substitution/extension
- Low-power operation: 8mA typical supply current
- 6-pin module package

## Pin Configuration
| Pin | Name  | Type    | Description                                    |
|-----|-------|---------|------------------------------------------------|
| 1   | VCC   | Power   | Supply voltage (5.0V DC)                       |
| 2   | GND   | Ground  | Ground reference                               |
| 3   | VOUT  | Output  | Analog voltage output (0–5V, proportional to temperature) |
| 4   | REXT+ | Input   | External thermistor input, positive terminal   |
| 5   | REXT- | Input   | External thermistor input, negative terminal   |
| 6   | SEL   | Control | Sensor select: LOW = onboard NTC, HIGH = external REXT |

## Absolute Maximum Ratings
| Parameter              | Min  | Max   | Unit |
|------------------------|------|-------|------|
| Supply Voltage (VCC)   | -0.3 | 7.0   | V    |
| Output Current (VOUT)  | —    | 5     | mA   |
| REXT Input Voltage     | -0.3 | VCC+0.3 | V |
| Operating Temperature  | -40  | 125   | °C   |
| Storage Temperature    | -55  | 150   | °C   |

## Electrical Characteristics
Conditions: VCC = 5.0V, TA = 25°C unless otherwise noted.

| Parameter                  | Symbol   | Condition            | Min   | Typ   | Max   | Unit |
|----------------------------|----------|----------------------|-------|-------|-------|------|
| Supply Current             | ICC      | No load on VOUT      | 2     | 8     | 15    | mA   |
| Output Voltage at -20°C   | VOUT_N20 | R = 96,358Ω         | 4.50  | 4.70  | 4.90  | V    |
| Output Voltage at 0°C     | VOUT_0   | R = 27,280Ω         | 3.60  | 3.75  | 3.90  | V    |
| Output Voltage at 25°C    | VOUT_25  | Onboard NTC, ambient | 2.40  | 2.50  | 2.60  | V    |
| Output Voltage at 50°C    | VOUT_50  | R = 4,160Ω          | 1.30  | 1.45  | 1.60  | V    |
| Output Voltage at 100°C   | VOUT_100 | R = 680Ω            | 0.30  | 0.42  | 0.55  | V    |
| Output Voltage at 120°C   | VOUT_120 | R = 342Ω            | 0.05  | 0.15  | 0.25  | V    |
| Temperature Accuracy       | TACC     | 0°C to 80°C         | —     | ±1.5  | ±2.0  | °C   |
| Output Load Capability     | IOUT     | VOUT deviation < 50mV| —    | 2     | —     | mA   |
| Output Impedance           | ZOUT     | —                    | —     | 500   | 1000  | Ω    |

## Functional Description
The TMP-NTC10K module uses a voltage divider formed by the NTC thermistor and a precision reference resistor, followed by a linearization and amplification stage. The NTC thermistor's resistance decreases exponentially with rising temperature according to the Steinhart-Hart equation, approximated by the simplified B-parameter model:

R(T) = R25 × exp(B × (1/T - 1/T25))

Where R25 = 10,000Ω, B = 3950K, and T is in Kelvin.

The raw voltage divider output is non-linear, so an op-amp-based linearization circuit applies piecewise correction to produce a substantially linear voltage output across the -20°C to 120°C range. The output follows approximately:

VOUT ≈ 5.0 - (T + 20) × (5.0 / 140)

where T is temperature in °C, giving roughly 35.7mV/°C sensitivity.

The SEL pin controls an analog switch that selects between the onboard NTC thermistor and the external REXT+/REXT- inputs. When SEL is LOW (or floating via internal pull-down), the onboard NTC is used. When SEL is HIGH, the external resistance input is selected, allowing substitution of a precision resistance for calibration or connection of a remote thermistor.

## Protection Features
- **Input overvoltage clamp:** Internal ESD diodes clamp REXT inputs to VCC and GND
- **Output short-circuit protection:** VOUT can withstand continuous short to GND without damage (current limited by output impedance)
- **Reverse polarity:** No built-in reverse polarity protection on VCC; external diode recommended

## Application Circuit
Typical application requires:
- 100nF ceramic decoupling capacitor on VCC to GND (close to pins 1 and 2)
- VOUT can connect directly to a microcontroller ADC input (high impedance)
- For loads requiring more than 2mA, buffer VOUT with a unity-gain op-amp
- When using external thermistor, connect between REXT+ and REXT- and drive SEL high

# IOX-16CH — Datasheet

## General Description
The IOX-16CH is a 16-bit I/O expander with I2C serial interface. It provides 16 general-purpose bidirectional I/O pins organized as two 8-bit ports (Port A and Port B). Each pin can be independently configured as input or output, with configurable internal pull-up resistors and interrupt-on-change capability. The device supports up to 8 units on a single I2C bus via three hardware address pins (A0, A1, A2).

## Key Features
- 16 bidirectional I/O pins (Port A: PA0–PA7, Port B: PB0–PB7)
- I2C interface: up to 400kHz (Fast mode) and 1.7MHz (High-speed mode)
- 3 hardware address pins for up to 8 devices per bus
- Supply voltage: 2.7V to 5.5V
- Output drive: 25mA sink, 10mA source per pin
- Configurable internal pull-up resistors (100kohm)
- Interrupt output (INT, active low, open-drain) on input change
- Configurable interrupt-on-change per pin
- Power-on reset to known state (all pins inputs with pull-ups enabled)
- 28-pin SSOP package

## Pin Configuration
| Pin | Name | Type    | Description                                    |
|-----|------|---------|------------------------------------------------|
| 1   | VCC  | Power   | Supply voltage (2.7–5.5V DC)                   |
| 2   | GND  | Ground  | Ground reference                               |
| 3   | SDA  | Input   | I2C data line (open-drain, requires pull-up)   |
| 4   | SCL  | Input   | I2C clock line (open-drain, requires pull-up)  |
| 5   | A0   | Input   | Address bit 0 (tie to VCC or GND)              |
| 6   | A1   | Input   | Address bit 1 (tie to VCC or GND)              |
| 7   | A2   | Input   | Address bit 2 (tie to VCC or GND)              |
| 8   | INT  | Output  | Interrupt output (open-drain, active low)      |
| 9   | RST  | Control | Hardware reset (active low, internal pull-up)  |
| 10  | PA0  | Input   | Port A bit 0 (bidirectional I/O)               |
| 11  | PA1  | Input   | Port A bit 1 (bidirectional I/O)               |
| 12  | PA2  | Input   | Port A bit 2 (bidirectional I/O)               |
| 13  | PA3  | Input   | Port A bit 3 (bidirectional I/O)               |
| 14  | PA4  | Input   | Port A bit 4 (bidirectional I/O)               |
| 15  | PA5  | Input   | Port A bit 5 (bidirectional I/O)               |
| 16  | PA6  | Input   | Port A bit 6 (bidirectional I/O)               |
| 17  | PA7  | Input   | Port A bit 7 (bidirectional I/O)               |
| 18  | PB0  | Input   | Port B bit 0 (bidirectional I/O)               |
| 19  | PB1  | Input   | Port B bit 1 (bidirectional I/O)               |
| 20  | PB2  | Input   | Port B bit 2 (bidirectional I/O)               |
| 21  | PB3  | Input   | Port B bit 3 (bidirectional I/O)               |
| 22  | PB4  | Input   | Port B bit 4 (bidirectional I/O)               |
| 23  | PB5  | Input   | Port B bit 5 (bidirectional I/O)               |
| 24  | PB6  | Input   | Port B bit 6 (bidirectional I/O)               |
| 25  | PB7  | Input   | Port B bit 7 (bidirectional I/O)               |
| 26  | NC   | NC      | No connection                                  |
| 27  | NC   | NC      | No connection                                  |
| 28  | NC   | NC      | No connection                                  |

## Absolute Maximum Ratings
| Parameter              | Min  | Max  | Unit |
|------------------------|------|------|------|
| Supply Voltage (VCC)   | -0.3 | 6.5  | V    |
| I/O Pin Voltage        | -0.3 | VCC + 0.3 | V |
| Output Sink Current    | —    | 35   | mA   |
| Output Source Current  | —    | 15   | mA   |
| Total Package Power    | —    | 700  | mW   |
| Operating Temperature  | -40  | 85   | °C   |
| Storage Temperature    | -65  | 150  | °C   |

## Electrical Characteristics
Conditions: VCC = 5.0V, TA = 25°C unless otherwise noted.

| Parameter                    | Symbol  | Condition                      | Min    | Typ    | Max    | Unit   |
|------------------------------|---------|--------------------------------|--------|--------|--------|--------|
| Supply Current (standby)     | ICC_SB  | All pins inputs, I2C idle      | 1      | 20     | 100    | µA     |
| Supply Current (operating)   | ICC_OP  | I2C active, 400kHz             | —      | 200    | 500    | µA     |
| Output High Voltage          | VOH     | IOH = -3mA                     | 4.0    | 4.6    | —      | V      |
| Output Low Voltage           | VOL     | IOL = 20mA                     | —      | 0.3    | 0.6    | V      |
| Output Low Voltage (light)   | VOL_L   | IOL = 8mA                      | —      | 0.15   | 0.4    | V      |
| Input High Voltage           | VIH     | —                              | 2.0    | —      | —      | V      |
| Input Low Voltage            | VIL     | —                              | —      | —      | 0.8    | V      |
| Input Leakage Current        | ILI     | Pin configured as input        | -1     | —      | 1      | µA     |
| Pull-Up Resistance           | RPU     | Internal pull-up enabled       | 50     | 100    | 200    | kohm   |
| INT Pin Low Voltage          | VINT_L  | IINT = 5mA                     | —      | 0.2    | 0.4    | V      |
| INT Pin Leakage              | IINT_LK | No interrupt, V = 5V           | —      | 0.01   | 1      | µA     |
| I2C Clock Frequency          | fSCL    | Standard/Fast/High-speed       | 0      | —      | 1700   | kHz    |
| I2C Input Low                | VIL_I2C | SDA, SCL                       | —      | —      | 1.5    | V      |
| I2C Input High               | VIH_I2C | SDA, SCL                       | 2.1    | —      | —      | V      |
| Interrupt Response Time      | tINT    | Input change to INT assertion  | —      | 5      | 25     | µs     |
| Power-On Reset Time          | tPOR    | VCC ramp to ready              | —      | 10     | 50     | ms     |

## Functional Description
The IOX-16CH is accessed via the I2C bus at a 7-bit address of 0b0100[A2][A1][A0], giving a base address of 0x20 when all address pins are low. The device contains a set of 8-bit registers for each port:

| Register | Address | Description                    |
|----------|---------|--------------------------------|
| IODIRA   | 0x00    | Port A direction (1=input, 0=output) |
| IODIRB   | 0x01    | Port B direction               |
| IPOLA    | 0x02    | Port A input polarity invert   |
| IPOLB    | 0x03    | Port B input polarity invert   |
| GPINTENA | 0x04    | Port A interrupt-on-change enable |
| GPINTENB | 0x05    | Port B interrupt-on-change enable |
| DEFVALA  | 0x06    | Port A default compare value   |
| DEFVALB  | 0x07    | Port B default compare value   |
| INTCONA  | 0x08    | Port A interrupt control       |
| INTCONB  | 0x09    | Port B interrupt control       |
| GPPUA    | 0x0A    | Port A pull-up enable          |
| GPPUB    | 0x0B    | Port B pull-up enable          |
| GPIOA    | 0x12    | Port A GPIO register (read/write) |
| GPIOB    | 0x13    | Port B GPIO register (read/write) |
| INTCAPA  | 0x10    | Port A interrupt capture       |
| INTCAPB  | 0x11    | Port B interrupt capture       |

On power-on reset, all pins are configured as inputs (IODIR = 0xFF) with pull-ups enabled (GPPU = 0xFF) and interrupts disabled (GPINTEN = 0x00).

When a pin is configured as an output, writing to the GPIO register drives the corresponding pin high or low. When configured as an input, reading the GPIO register returns the pin state. The interrupt-on-change feature monitors selected input pins and asserts the INT output when any monitored pin changes state. The interrupt is cleared by reading the INTCAP register.

## Protection Features
- **ESD Protection:** All I/O pins have internal ESD clamp diodes to VCC and GND (±4kV HBM)
- **Output Current Limiting:** No internal current limiting; external series resistors recommended for driving LEDs or high-current loads
- **Power-On Reset:** Internal POR circuit ensures known register state on power-up
- **I2C Bus Timeout:** Integrated bus timeout resets the I2C state machine if SCL is held low for more than 35ms

## Application Circuit
Typical application requires:
- 100nF ceramic decoupling capacitor from VCC to GND (close to pins 1 and 2)
- 4.7kohm pull-up resistors on SDA and SCL to VCC
- 10kohm pull-up resistor on INT to VCC (if interrupt is used)
- RST pin connected to VCC via 10kohm resistor (or driven by microcontroller for hardware reset)
- Address pins (A0, A1, A2) tied to VCC or GND as needed

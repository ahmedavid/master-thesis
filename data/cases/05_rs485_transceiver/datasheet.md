# RS485-TXRX — Datasheet

## General Description
The RS485-TXRX is a half-duplex RS-485 transceiver module designed for industrial communication networks. It converts TTL-level UART signals to differential RS-485 bus signals, supporting data rates up to 10 Mbps over twisted-pair cabling. The module features jumper-selectable 3.3V or 5V operation, integrated +/-15kV ESD protection on the bus pins, and a fail-safe receiver that guarantees a known output state when the bus is open or shorted. An on-board switchable 120-ohm termination resistor simplifies end-of-line wiring.

## Key Features
- Half-duplex RS-485 transceiver (TIA/EIA-485 compliant)
- Data rate: up to 10 Mbps
- Supply voltage: 3.3V or 5.0V (jumper-selectable)
- Quiescent current: 1.5mA typical (idle, no bus activity)
- Differential output voltage (VOD): 2.5V typical into 54-ohm load
- Receiver input threshold: +/-200mV (true fail-safe design)
- Integrated +/-15kV Human Body Model ESD protection on bus pins A and B
- Driver short-circuit current limiting: 150mA typical
- On-board 120-ohm termination resistor (enabled via TERM pin)
- Up to 256 nodes on a single bus segment
- 10-pin DIP module package

## Pin Configuration
| Pin | Name | Type    | Description                                                |
|-----|------|---------|------------------------------------------------------------|
| 1   | VCC  | Power   | Supply voltage input (3.3V or 5.0V, selected by jumper)   |
| 2   | GND  | Ground  | Ground reference                                           |
| 3   | DI   | Input   | Driver data input (TTL level, from UART TX)                |
| 4   | RO   | Output  | Receiver data output (TTL level, to UART RX)               |
| 5   | DE   | Input   | Driver enable (active high: high = driver on)              |
| 6   | RE   | Input   | Receiver enable (active low: low = receiver on)            |
| 7   | A    | Bus I/O | Non-inverting RS-485 bus line                              |
| 8   | B    | Bus I/O | Inverting RS-485 bus line                                  |
| 9   | TERM | Input   | Termination resistor enable (high = 120-ohm across A-B)   |
| 10  | NC   | —       | No connection (reserved)                                   |

## Absolute Maximum Ratings
| Parameter                          | Min   | Max   | Unit |
|------------------------------------|-------|-------|------|
| Supply Voltage (VCC)               | -0.3  | 6.0   | V    |
| Bus Pin Voltage (A, B)             | -8.0  | 12.5  | V    |
| Logic Input Voltage (DI, DE, RE)   | -0.3  | VCC+0.3 | V |
| Driver Output Short-Circuit Duration | —   | Continuous | — |
| ESD Rating (HBM) — Bus Pins       | —     | 15    | kV   |
| ESD Rating (HBM) — All Other Pins | —     | 4     | kV   |
| Operating Temperature              | -40   | 85    | deg C|
| Storage Temperature                | -65   | 150   | deg C|

## Electrical Characteristics
Conditions: VCC = 5.0V, TA = 25 deg C, RL = 54 ohm (two 27-ohm resistors to VCC/2 per TIA-485) unless otherwise noted.

| Parameter                         | Symbol     | Condition                          | Min   | Typ   | Max   | Unit |
|-----------------------------------|------------|------------------------------------|-------|-------|-------|------|
| Supply Current (idle)             | ICC_IDLE   | DE = low, RE = high, no bus load   | 0.5   | 1.5   | 5.0   | mA   |
| Supply Current (driver active)    | ICC_DRV    | DE = high, DI = high, RL = 54 ohm | —     | 35    | 60    | mA   |
| Differential Output Voltage       | VOD        | DE = high, RL = 54 ohm            | 1.5   | 2.5   | 3.6   | V    |
| Output Voltage (A), DI = high     | VOA_H      | DE = high, RL = 54 ohm            | 2.0   | 3.4   | 3.8   | V    |
| Output Voltage (B), DI = high     | VOB_H      | DE = high, RL = 54 ohm            | 0.5   | 0.9   | 1.5   | V    |
| Output Voltage (A), DI = low      | VOA_L      | DE = high, RL = 54 ohm            | 0.5   | 0.9   | 1.5   | V    |
| Output Voltage (B), DI = low      | VOB_L      | DE = high, RL = 54 ohm            | 2.0   | 3.4   | 3.8   | V    |
| Receiver Input Threshold (high)   | VIT+       | V(A) - V(B), rising               | —     | —     | +200  | mV   |
| Receiver Input Threshold (low)    | VIT-       | V(A) - V(B), falling              | -200  | —     | —     | mV   |
| Receiver Output High Voltage      | VOH_RX     | RE = low, IOH = -4mA              | 2.4   | 3.3   | —     | V    |
| Receiver Output Low Voltage       | VOL_RX     | RE = low, IOL = 4mA               | —     | 0.2   | 0.4   | V    |
| Driver Short-Circuit Current      | ISC        | A or B shorted to GND             | —     | 150   | 250   | mA   |
| Bus Idle Fail-Safe Bias (A)       | VFS_A      | DE = low, bus open                 | —     | 2.8   | —     | V    |
| Bus Idle Fail-Safe Bias (B)       | VFS_B      | DE = low, bus open                 | —     | 2.2   | —     | V    |
| Bus Idle Fail-Safe Differential   | VFS_DIFF   | DE = low, bus open, V(A)-V(B)     | 200   | 600   | —     | mV   |
| Maximum Data Rate                 | fDATA      | RL = 54 ohm, cable < 10m          | —     | —     | 10    | Mbps |
| Driver Propagation Delay           | tPD_DRV   | DI to bus, RL = 54 ohm, CL = 50pF | —    | 25    | 50    | ns   |
| Receiver Propagation Delay         | tPD_RX    | Bus to RO, CL = 15pF              | —     | 30    | 60    | ns   |
| Driver Enable Time                | tEN        | DE rising to bus active            | —     | 40    | 100   | ns   |
| Driver Disable Time               | tDIS       | DE falling to bus high-Z           | —     | 40    | 100   | ns   |
| Input Logic High (DE, DI, TERM)   | VIH        | —                                  | 2.0   | —     | —     | V    |
| Input Logic Low (DE, DI, TERM)    | VIL        | —                                  | —     | —     | 0.8   | V    |
| RE Active Low Threshold           | VIL_RE     | —                                  | —     | —     | 0.8   | V    |
| Termination Resistance            | RTERM      | TERM = high                        | 108   | 120   | 132   | ohm  |

## Functional Description
The RS485-TXRX module implements a standard half-duplex RS-485 transceiver topology. The driver section accepts a TTL-level input on pin DI and generates a complementary differential output on bus pins A (non-inverting) and B (inverting). When DI is logic high, V(A) > V(B); when DI is logic low, V(B) > V(A). The driver is enabled when DE is logic high and enters a high-impedance state when DE is logic low, allowing multiple transceivers to share the bus.

The receiver section monitors the differential voltage between pins A and B and outputs the corresponding TTL logic level on pin RO. The receiver is enabled when RE is driven logic low (active-low control). When V(A) - V(B) > +200mV, RO outputs logic high; when V(A) - V(B) < -200mV, RO outputs logic low. The fail-safe feature ensures that RO outputs logic high (idle/mark) when the bus is open, shorted, or in a condition where V(A) - V(B) is in the undefined region between -200mV and +200mV.

In a typical UART application, DE and RE are tied together (active-high driver enable, active-low receiver enable are complementary by default). A microcontroller toggles this combined enable line to switch between transmit and receive modes. For the loopback test configuration, DE is held high and RE is held low simultaneously so the device both drives the bus and monitors its own output.

The TERM pin enables an on-board 120-ohm termination resistor across A and B. This should be enabled only on transceivers located at the physical ends of the bus cable.

## Protection Features
- **ESD Protection:** Integrated TVS diodes on bus pins A and B provide +/-15kV Human Body Model ESD protection. All other pins are protected to +/-4kV HBM.
- **Driver Short-Circuit Protection:** The driver output includes current limiting that restricts continuous short-circuit current to 250mA maximum. The driver can withstand indefinite short-circuit to GND, VCC, or the opposing bus pin without damage.
- **Thermal Shutdown:** If the junction temperature exceeds 170 deg C (due to prolonged short-circuit or excessive bus contention), the driver is disabled automatically. Auto-recovery occurs when the temperature drops below 150 deg C.
- **Bus Fault Tolerance:** The bus pins withstand continuous voltages from -8V to +12.5V without damage, allowing operation in systems with ground potential differences.

## Application Circuit
Typical application requires:
- 100nF ceramic decoupling capacitor from VCC to GND (close to pins 1 and 2)
- 10uF bulk capacitor from VCC to GND (near module power input)
- Connect DI to microcontroller UART TX, RO to microcontroller UART RX
- Connect DE and RE together to a microcontroller GPIO for transmit/receive direction control (high = transmit, low = receive)
- Twisted-pair cable from A and B to remote transceiver node(s)
- Set TERM pin high on the two transceivers at each physical end of the bus; leave low on intermediate nodes
- Optional: 560-ohm pull-up on A to VCC and 560-ohm pull-down on B to GND for additional fail-safe biasing on long bus runs

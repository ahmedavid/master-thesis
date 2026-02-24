# RLY-4CH — Datasheet

## General Description
The RLY-4CH is a 4-channel relay control board featuring opto-isolated SPDT (Single-Pole Double-Throw) relays. Each channel is independently controlled by a 3.3V/5V compatible active-low logic input. Optical isolation between the logic inputs and the relay coils provides galvanic separation, allowing the relay coil supply to be independent of the logic supply. The board is designed for switching medium-power AC and DC loads in industrial automation, home automation, and test equipment applications.

## Key Features
- 4 independent SPDT relay channels
- Contact rating: 10A @ 250VAC / 10A @ 30VDC
- Opto-isolated inputs for galvanic separation between logic and coil circuits
- Logic input compatible with 3.3V and 5V logic levels (active low)
- Relay coil supply: 5V DC (separate from logic supply)
- Per-channel status LED indicators
- Low contact resistance: < 100 milliohms
- Operate time: < 10ms typical
- 12-pin module (headers) + 16-pin screw terminal (contacts)

## Pin Configuration
| Pin | Name      | Type    | Description                                       |
|-----|-----------|---------|---------------------------------------------------|
| 1   | VCC_LOGIC | Power   | Logic supply voltage (3.3V or 5V DC)              |
| 2   | GND_LOGIC | Ground  | Logic ground reference                            |
| 3   | VCC_RELAY | Power   | Relay coil supply voltage (5V DC)                 |
| 4   | GND_RELAY | Ground  | Relay coil ground reference                       |
| 5   | IN1       | Input   | Channel 1 control input (active low, opto-isolated) |
| 6   | IN2       | Input   | Channel 2 control input (active low, opto-isolated) |
| 7   | IN3       | Input   | Channel 3 control input (active low, opto-isolated) |
| 8   | IN4       | Input   | Channel 4 control input (active low, opto-isolated) |
| 9   | COM1      | Output  | Channel 1 common contact terminal                 |
| 10  | NO1       | Output  | Channel 1 normally-open contact terminal           |
| 11  | NC1       | Output  | Channel 1 normally-closed contact terminal         |
| 12  | COM2      | Output  | Channel 2 common contact terminal                 |
| 13  | NO2       | Output  | Channel 2 normally-open contact terminal           |
| 14  | NC2       | Output  | Channel 2 normally-closed contact terminal         |
| 15  | COM3      | Output  | Channel 3 common contact terminal                 |
| 16  | NO3       | Output  | Channel 3 normally-open contact terminal           |
| 17  | NC3       | Output  | Channel 3 normally-closed contact terminal         |
| 18  | COM4      | Output  | Channel 4 common contact terminal                 |
| 19  | NO4       | Output  | Channel 4 normally-open contact terminal           |
| 20  | NC4       | Output  | Channel 4 normally-closed contact terminal         |

## Absolute Maximum Ratings
| Parameter                   | Min  | Max  | Unit |
|-----------------------------|------|------|------|
| Logic Supply Voltage        | -0.3 | 7.0  | V    |
| Relay Coil Supply Voltage   | -0.3 | 6.0  | V    |
| Input Pin Voltage           | -0.3 | 7.0  | V    |
| Contact Switching Voltage   | —    | 250  | VAC  |
| Contact Switching Current   | —    | 10   | A    |
| Operating Temperature       | -25  | 70   | °C   |
| Storage Temperature         | -40  | 85   | °C   |

## Electrical Characteristics
Conditions: VCC_RELAY = 5.0V, VCC_LOGIC = 5.0V, TA = 25°C unless otherwise noted.

| Parameter                    | Symbol  | Condition                        | Min   | Typ   | Max   | Unit    |
|------------------------------|---------|----------------------------------|-------|-------|-------|---------|
| Coil Current (single relay)  | I_COIL  | One relay energized              | 70    | 80    | 90    | mA      |
| Coil Current (all relays)    | I_4COIL | All four relays energized        | 280   | 320   | 360   | mA      |
| Logic Supply Current (idle)  | I_LOGIC | All inputs high (inactive)       | —     | 2     | 5     | mA      |
| Input Low Voltage (active)   | VIL     | Relay energizes                  | —     | —     | 0.8   | V       |
| Input High Voltage (inactive)| VIH     | Relay de-energizes               | 2.0   | —     | —     | V       |
| Opto-coupler Forward Current | IF      | Input driven low                 | 5     | 10    | 15    | mA      |
| NO Contact Resistance        | R_NO    | Relay energized, I = 1A         | —     | 50    | 100   | milliohm|
| NC Contact Resistance        | R_NC    | Relay de-energized, I = 1A      | —     | 50    | 100   | milliohm|
| Operate Time (energize)      | t_OP    | From input low to NO closure     | —     | 7     | 10    | ms      |
| Release Time (de-energize)   | t_RL    | From input high to NO opening    | —     | 5     | 8     | ms      |
| Coil-to-Contact Isolation    | R_ISO   | At 100V DC, all contacts open    | 100   | 500   | —     | Mohm    |
| Contact Bounce Time          | t_BNC   | NO contact closure               | —     | 2     | 5     | ms      |
| Status LED Forward Voltage   | V_LED   | Per channel, IF = 10mA          | —     | 2.0   | 2.4   | V       |

## Functional Description
Each channel of the RLY-4CH consists of an opto-coupler input stage, a transistor driver, and a SPDT relay. When the input pin (IN1–IN4) is driven low, the opto-coupler LED turns on, causing the phototransistor to conduct. This drives a small-signal NPN transistor that switches the relay coil. A flyback diode across each relay coil suppresses the inductive voltage spike when the coil is de-energized.

The optical isolation between the input logic side (VCC_LOGIC, GND_LOGIC) and the relay coil side (VCC_RELAY, GND_RELAY) allows the two supply domains to be completely independent. This is important in applications where the relay coils may share a supply with noisy loads, preventing ground loops and voltage spikes from coupling back to the microcontroller logic.

Each channel has an indicator LED that illuminates when the corresponding relay is energized, providing visual status feedback.

The relay contacts are SPDT configuration: COM (common) connects to NO (normally-open) when energized, and to NC (normally-closed) when de-energized. The changeover is break-before-make, meaning the moving contact briefly disconnects from both terminals during switching.

## Protection Features
- **Flyback Diode:** Each relay coil has a reverse-biased diode across it to clamp inductive kickback voltage, protecting the driver transistor during relay de-energization.
- **Opto-Isolation:** The optical isolation provides a minimum of 3.75kV isolation voltage between the logic input and the relay coil, protecting sensitive logic circuits from relay-side transients.
- **Contact Arc Suppression:** No built-in arc suppression on contacts. External RC snubber recommended for inductive AC loads.

## Application Circuit
Typical application:
- VCC_LOGIC connected to microcontroller 3.3V or 5V supply
- VCC_RELAY connected to a separate 5V supply capable of at least 400mA (for all four relays simultaneously)
- GND_LOGIC and GND_RELAY may be connected together if isolation is not required
- Input pins (IN1–IN4) driven by GPIO pins, active low
- Internal pull-up resistors on inputs hold relays de-energized when inputs are floating
- For inductive AC loads, add a 100nF + 100 ohm RC snubber across COM and NO/NC contacts

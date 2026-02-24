# Test Description: RS485-TXRX End-of-Line Test

## Device Under Test
- **Device:** RS485-TXRX
- **Category:** RS-485 Transceiver Module
- **Description:** Half-duplex RS-485 transceiver module with integrated ESD protection, jumper-selectable 3.3V/5V supply, and data rates up to 10 Mbps

## Test Equipment Required
- Digital Multimeter (DMM) — supply current, DC voltage, and resistance measurements
- Oscilloscope — differential output waveform and bus voltage measurements
- Power Supply — provide 5V DC to DUT VCC
- Signal Generator — generate TTL-level UART data on DI pin
- Logic Analyzer — capture and decode received UART data on RO pin

## Test Conditions
- **Ambient Temperature:** 25 deg C +/- 5 deg C
- **Input Power:** DC 5.0V nominal (from bench power supply, current limit 500mA)
- **Warm-up Time:** 10 seconds after enabling supply

## Test Procedures

### Test 1: Supply Current — Idle
- **Description:** Verify quiescent supply current with no bus activity and driver disabled
- **Setup:** Set supply to 5.0V with 500mA current limit. Set DE low (driver disabled) and RE high (receiver disabled). No bus load connected. Enable supply output. Wait for warm-up.
- **Measurement:** Measure DC current drawn from VCC using DMM in series with supply
- **Pass Criteria:** 0.5mA <= ICC_IDLE <= 5.0mA
- **Failure Action:** FAIL — Record measured current

### Test 2: Driver Output Differential Voltage (VOD)
- **Description:** Verify the differential output voltage between bus pins A and B when the driver is enabled and transmitting a logic high
- **Setup:** Set supply to 5.0V. Set DE high (driver enabled), RE high (receiver disabled). Apply logic high on DI pin. Connect a 54-ohm load resistor across bus pins A and B (standard RS-485 termination of two 120-ohm resistors in parallel at each end, simplified as a single resistor for bench test). Wait 1 second for settling.
- **Measurement:** Measure DC voltage from A to GND and B to GND using DMM. Calculate VOD = V(A) - V(B).
- **Pass Criteria:** 1.5V <= VOD <= 3.6V (RS-485 standard requires minimum 1.5V with 54-ohm load)
- **Failure Action:** FAIL — Record both pin voltages and computed differential

### Test 3: Receiver Input Threshold Verification
- **Description:** Verify that the receiver correctly detects a valid differential input and outputs the corresponding logic level on RO
- **Setup:** Set supply to 5.0V. Set DE low (driver disabled), RE low (receiver enabled). Apply +300mV differential across A-B (A higher than B) using signal generator to confirm logic high detection on RO.
- **Measurement:** Measure digital state of RO pin using logic analyzer. RO should be logic high (1).
- **Pass Criteria:** RO = 1 (logic high) when V(A) - V(B) >= +200mV
- **Failure Action:** FAIL — Record RO state and applied differential voltage

### Test 4: Data Loopback at 9600 Baud
- **Description:** Verify end-to-end data path by transmitting a known byte on DI and receiving it back on RO through an external bus loopback
- **Setup:** Set supply to 5.0V. Connect bus pins A and B to a second RS-485 transceiver (loopback adapter) that echoes received data. Set DUT DE high and RE low (simultaneous transmit and receive). Configure signal generator to send UART data at 9600 baud, 8N1 format, transmitting byte 0x55 on DI.
- **Measurement:** Capture UART data on RO pin using logic analyzer configured for 9600 baud, 8N1. Read received byte.
- **Pass Criteria:** Received byte on RO = 0x55 (exact match)
- **Failure Action:** FAIL — Record received byte value

### Test 5: Driver Short-Circuit Current Limit
- **Description:** Verify that the driver output current is limited when the bus is shorted, protecting the transceiver from damage
- **Setup:** Set supply to 5.0V. Set DE high (driver enabled). Apply logic high on DI. Short bus pin A directly to GND through a DMM in current-measurement mode.
- **Measurement:** Measure DC current flowing from pin A to GND using DMM
- **Pass Criteria:** I_SHORT <= 250mA (driver current limit must engage)
- **Failure Action:** FAIL — Record measured short-circuit current

### Test 6: Bus Bias Voltage — Idle Fail-Safe
- **Description:** Verify that the bus pins maintain a valid fail-safe bias when the bus is idle (no driver active), ensuring the receiver does not interpret noise as valid data
- **Setup:** Set supply to 5.0V. Set DE low (driver disabled), RE low (receiver enabled). Leave bus pins A and B open (no external driver). No termination connected.
- **Measurement:** Measure DC voltage at pin A relative to GND and pin B relative to GND using DMM. Verify that V(A) > V(B) by at least 200mV (fail-safe threshold) or that RO outputs logic high (idle = mark).
- **Pass Criteria:** V(A) - V(B) >= 200mV, or RO = 1 (logic high indicating idle/mark state)
- **Failure Action:** WARN — Record measured bus voltages and RO state

## Test Sequence Notes
- Tests 1 through 4 should be performed in order before Test 5 (short-circuit test may stress the driver)
- After Test 5, allow 5 seconds recovery time before proceeding to Test 6
- The loopback adapter for Test 4 must be verified functional before beginning the test sequence
- Disconnect all bus loads and external connections before powering off the DUT
- If Test 5 causes thermal protection to activate, power-cycle the DUT and wait 30 seconds before re-testing

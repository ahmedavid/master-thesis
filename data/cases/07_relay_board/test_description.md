# Test Description: RLY-4CH End-of-Line Test

## Device Under Test
- **Device:** RLY-4CH
- **Category:** Relay Control Board
- **Description:** 4-channel opto-isolated SPDT relay module with 3.3V/5V compatible logic inputs, rated for 10A @ 250VAC / 10A @ 30VDC contact switching

## Test Equipment Required
- Digital Multimeter (DMM) — coil current, contact resistance, and DC voltage measurements
- DC Power Supply — provide 5V relay coil supply and 5V logic supply
- Source Measure Unit (SMU) — precision logic-level drive and threshold characterization
- Oscilloscope — switching time measurement
- Logic Analyzer — digital state monitoring of relay outputs

## Test Conditions
- **Ambient Temperature:** 25°C +/- 5°C
- **Input Power:** DC 5V relay coil supply (current limit 500mA), DC 5V logic supply (current limit 100mA)
- **Warm-up Time:** 5 seconds after enabling power supplies

## Test Procedures

### Test 1: Coil Current Draw — Single Relay Energized
- **Description:** Verify that a single relay coil draws current within the specified range when energized via its opto-isolated input
- **Setup:** Apply 5V to VCC_RELAY and VCC_LOGIC. All inputs (IN1-IN4) are high (relays de-energized, active-low logic). Drive IN1 low (0V) to energize relay 1. Wait 500ms for coil current to stabilize.
- **Measurement:** Measure DC current drawn from the VCC_RELAY supply using DMM in series
- **Pass Criteria:** 70mA <= I_COIL <= 90mA
- **Failure Action:** FAIL — Record measured coil current

### Test 2: Logic Input Threshold
- **Description:** Verify relay activates (NO contact closes) at correct logic-low input threshold and deactivates at correct logic-high threshold
- **Setup:** Apply 5V to VCC_RELAY and VCC_LOGIC. Use SMU to sweep IN1 voltage from 5V downward. Monitor relay 1 NO contact state via a low-voltage continuity measurement on COM1-NO1.
- **Measurement:** Set SMU output to 0.8V on IN1 (guaranteed active-low region). Measure digital state of COM1-NO1 contact (closed = low resistance). Then set SMU to 2.0V on IN1 (guaranteed inactive-high region). Measure digital state of COM1-NO1 contact (open = high resistance).
- **Pass Criteria:** At IN1 = 0.8V, relay is energized (COM1-NO1 resistance < 1 ohm). At IN1 = 2.0V, relay is de-energized (COM1-NO1 resistance > 1M ohm).
- **Failure Action:** FAIL — Record input voltage and contact state

### Test 3: Contact Resistance — NO Contact (Relay Energized)
- **Description:** Verify the normally-open contact resistance is within specification when the relay is energized
- **Setup:** Apply 5V to VCC_RELAY and VCC_LOGIC. Drive IN1 low (0V) to energize relay 1. Wait 100ms for contacts to fully close.
- **Measurement:** Measure resistance from COM1 to NO1 using DMM in 4-wire ohms mode
- **Pass Criteria:** R_NO <= 100 milliohms
- **Failure Action:** FAIL — Record measured contact resistance

### Test 4: Contact Resistance — NC Contact (Relay De-energized)
- **Description:** Verify the normally-closed contact resistance is within specification when the relay is de-energized
- **Setup:** Apply 5V to VCC_RELAY and VCC_LOGIC. All inputs high (relays de-energized). Wait 100ms for contacts to settle.
- **Measurement:** Measure resistance from COM1 to NC1 using DMM in 4-wire ohms mode
- **Pass Criteria:** R_NC <= 100 milliohms
- **Failure Action:** FAIL — Record measured contact resistance

### Test 5: Switching Time — Energize (Operate Time)
- **Description:** Measure the time from input signal assertion (IN1 driven low) to NO contact closure
- **Setup:** Apply 5V to VCC_RELAY and VCC_LOGIC. Ensure relay 1 is de-energized (IN1 high). Configure oscilloscope channel 1 on IN1 signal, channel 2 across COM1-NO1 with low-voltage DC excitation. Set trigger on channel 1 falling edge.
- **Measurement:** Drive IN1 from high to low. Measure rise time (time from IN1 falling edge to COM1-NO1 contact closure) using oscilloscope
- **Pass Criteria:** t_operate <= 10ms
- **Failure Action:** FAIL — Record measured switching time

### Test 6: Isolation Resistance — Coil to Contacts
- **Description:** Verify the galvanic isolation between the relay coil circuit and the contact circuit meets minimum specification
- **Setup:** De-energize all relays (all inputs high). Disconnect VCC_RELAY. Configure SMU to source 100V DC at the coil terminal pair of relay 1 while measuring leakage current through COM1.
- **Measurement:** Apply 100V between coil terminal and COM1 contact using SMU. Measure leakage current. Calculate isolation resistance as R_ISO = 100V / I_LEAKAGE.
- **Pass Criteria:** R_ISO >= 100M ohms (leakage current < 1 microamp at 100V)
- **Failure Action:** FAIL — Record measured isolation resistance

## Test Sequence Notes
- Tests 1-5 must be performed before Test 6 (isolation test requires power supply disconnection)
- Allow 200ms settling time between relay state changes to avoid contact bounce effects
- Test 5 requires a single-shot trigger capture; ensure oscilloscope is armed before driving IN1
- After Test 6, reconnect VCC_RELAY and verify relay 1 still operates correctly before proceeding to next DUT
- All tests are performed on channel 1 only; in production, repeat Tests 1-5 for all four channels

# Test Description: PGA-8X End-of-Line Test

## Device Under Test
- **Device:** PGA-8X
- **Category:** Programmable Gain Amplifier
- **Description:** Single-ended analog amplifier module with digitally selectable gain (x1, x2, x4, x8) controlled via 2-bit logic input

## Test Equipment Required
- Digital Multimeter (DMM) — output voltage measurements with high accuracy
- DC Power Supply — provide dual ±5V supply to DUT
- Source Measure Unit (SMU) — provide precision DC input voltage to DUT
- Signal Generator — provide logic levels for gain select pins and shutdown control

## Test Conditions
- **Ambient Temperature:** 25°C ± 5°C
- **Input Power:** Dual supply ±5V (from bench power supply, current limit 100mA per rail)
- **Warm-up Time:** 10 seconds after enabling supplies

## Test Procedures

### Test 1: Supply Current — Quiescent
- **Description:** Verify quiescent supply current with no input signal applied
- **Setup:** Set power supply to +5V and -5V with 100mA current limit per rail. Connect VIN+ to GND (0V input). Set gain to x1 (G0 = low, G1 = low). SHDN pin high (active operation).
- **Measurement:** Measure total DC current drawn from the +5V supply using DMM
- **Pass Criteria:** 3mA ≤ IQ ≤ 8mA
- **Failure Action:** FAIL — Record measured current

### Test 2: Gain Accuracy — x1
- **Description:** Verify output voltage accuracy at gain x1 with a known DC input
- **Setup:** Set gain to x1 (G0 = low, G1 = low). Apply +1.000V DC to VIN+ using SMU. VIN- connected to GND.
- **Measurement:** Measure DC voltage at VOUT using DMM after 1 second settling
- **Pass Criteria:** 0.990V ≤ VOUT ≤ 1.010V (±1% gain error)
- **Failure Action:** FAIL — Record measured output voltage

### Test 3: Gain Accuracy — x2
- **Description:** Verify output voltage accuracy at gain x2 with a known DC input
- **Setup:** Set gain to x2 (G0 = high, G1 = low). Apply +1.000V DC to VIN+ using SMU.
- **Measurement:** Measure DC voltage at VOUT using DMM after 1 second settling
- **Pass Criteria:** 1.980V ≤ VOUT ≤ 2.020V (±1% gain error)
- **Failure Action:** FAIL — Record measured output voltage

### Test 4: Gain Accuracy — x4
- **Description:** Verify output voltage accuracy at gain x4 with a known DC input
- **Setup:** Set gain to x4 (G0 = low, G1 = high). Apply +0.500V DC to VIN+ using SMU.
- **Measurement:** Measure DC voltage at VOUT using DMM after 1 second settling
- **Pass Criteria:** 1.980V ≤ VOUT ≤ 2.020V (±1% gain error)
- **Failure Action:** FAIL — Record measured output voltage

### Test 5: Gain Accuracy — x8
- **Description:** Verify output voltage accuracy at gain x8 with a known DC input
- **Setup:** Set gain to x8 (G0 = high, G1 = high). Apply +0.250V DC to VIN+ using SMU.
- **Measurement:** Measure DC voltage at VOUT using DMM after 1 second settling
- **Pass Criteria:** 1.980V ≤ VOUT ≤ 2.020V (±1% gain error)
- **Failure Action:** FAIL — Record measured output voltage

### Test 6: Output Offset Voltage
- **Description:** Verify output DC offset voltage with input grounded
- **Setup:** Set gain to x8 (maximum gain, worst-case offset). Connect VIN+ to GND (0V input). VIN- connected to GND.
- **Measurement:** Measure DC voltage at VOUT using DMM after 1 second settling
- **Pass Criteria:** -10mV ≤ VOUT ≤ +10mV
- **Failure Action:** WARN — Record measured offset voltage

### Test 7: Shutdown Current
- **Description:** Verify supply current drops to microamp level when SHDN is asserted
- **Setup:** Drive SHDN pin low (0V) to put device in shutdown. Wait 1 second.
- **Measurement:** Measure DC current drawn from +5V supply using DMM
- **Pass Criteria:** ISHDN ≤ 10µA
- **Failure Action:** FAIL — Record measured shutdown current

## Test Sequence Notes
- Tests 1–6 must be performed with SHDN pin high (active operation)
- Test 7 (shutdown test) should be performed last
- After Test 7, restore SHDN high and verify normal operation before next DUT
- Allow 1 second settling time between gain changes for internal switching transients to decay

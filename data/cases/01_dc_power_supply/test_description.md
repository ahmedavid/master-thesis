# Test Description: PSU-5V1A End-of-Line Test

## Device Under Test
- **Device:** PSU-5V1A
- **Category:** DC Power Supply
- **Description:** Fixed 5V/1A linear voltage regulator module for embedded systems

## Test Equipment Required
- Digital Multimeter (DMM) — output voltage and quiescent current measurements
- Electronic Load — simulate load conditions from 0 to 2A
- DC Power Supply — provide adjustable input voltage (7–20V) to DUT
- Oscilloscope — ripple and noise measurement

## Test Conditions
- **Ambient Temperature:** 25°C ± 5°C
- **Input Power:** DC 12V nominal (from bench power supply, current limit 2A)
- **Warm-up Time:** 30 seconds after enabling output

## Test Procedures

### Test 1: Output Voltage — No Load
- **Description:** Verify output voltage accuracy with no load connected
- **Setup:** Set input supply to 12.0V with 2A current limit. Ensure electronic load is disconnected (0A draw). Enable DUT output via EN pin (set high). Wait for warm-up.
- **Measurement:** Measure DC voltage at VOUT pin using DMM
- **Pass Criteria:** 4.95V ≤ VOUT ≤ 5.05V
- **Failure Action:** FAIL — Record measured value

### Test 2: Output Voltage — Full Load
- **Description:** Verify output voltage accuracy at maximum rated load (1A)
- **Setup:** Maintain input supply at 12.0V. Set electronic load to constant-current mode at 1.0A.
- **Measurement:** Measure DC voltage at VOUT pin using DMM after 2 second settling time
- **Pass Criteria:** 4.90V ≤ VOUT ≤ 5.10V
- **Failure Action:** FAIL — Record measured value

### Test 3: Line Regulation
- **Description:** Verify output voltage stability across the input voltage range
- **Setup:** Set electronic load to constant-current mode at 500mA. Sweep input voltage from 7V to 20V in steps.
- **Measurement:** Measure VOUT at VIN = 7V and VIN = 20V. Calculate the absolute difference.
- **Pass Criteria:** |VOUT(7V) − VOUT(20V)| ≤ 50mV
- **Failure Action:** FAIL — Record both voltage readings

### Test 4: Load Regulation
- **Description:** Verify output voltage stability from no load to full load
- **Setup:** Set input supply to 12.0V. Measure VOUT at 0mA load, then at 1000mA load.
- **Measurement:** Measure VOUT at both load conditions using DMM. Calculate absolute difference.
- **Pass Criteria:** |VOUT(0mA) − VOUT(1A)| ≤ 100mV
- **Failure Action:** FAIL — Record both voltage readings

### Test 5: Output Ripple and Noise
- **Description:** Verify output ripple voltage is within specification under full load
- **Setup:** Set input supply to 12.0V. Set electronic load to 1.0A. Configure oscilloscope for AC-coupled measurement on VOUT, 20MHz bandwidth limit.
- **Measurement:** Measure peak-to-peak voltage on VOUT using oscilloscope
- **Pass Criteria:** VRIPPLE ≤ 20mV peak-to-peak
- **Failure Action:** FAIL — Record measured ripple value

### Test 6: Overcurrent Protection
- **Description:** Verify that the overcurrent protection activates and limits output current
- **Setup:** Set input supply to 12.0V. Gradually ramp electronic load current from 1.0A toward 2.0A.
- **Measurement:** Set electronic load to 1.8A. Measure actual output current using DMM in series (or e-load current readback). Verify the output voltage has dropped below regulation indicating foldback.
- **Pass Criteria:** Output current at 1.8A load demand ≤ 1.5A (protection engaged), and VOUT < 4.0V (out of regulation)
- **Failure Action:** FAIL — Record measured current and voltage

## Test Sequence Notes
- Tests 1–5 must be performed before Test 6 (overcurrent test may trigger thermal protection)
- Allow 5 seconds settling time between load step changes
- After Test 6, power-cycle the DUT before any re-test to clear thermal protection state
- Disconnect electronic load before powering off the DUT

# Test Description: TMP-NTC10K End-of-Line Test

## Device Under Test
- **Device:** TMP-NTC10K
- **Category:** Temperature Sensor Module
- **Description:** NTC thermistor-based temperature sensor module with analog voltage output proportional to temperature

## Test Equipment Required
- Digital Multimeter (DMM) — voltage and resistance measurements
- DC Power Supply — provide 5V power to sensor module
- Precision Decade Resistance Box — simulate NTC thermistor resistance values for known temperatures
- Source Measure Unit (SMU) — verify output drive capability

## Test Conditions
- **Ambient Temperature:** 25°C ± 5°C
- **Input Power:** DC 5.0V (from bench power supply, current limit 100mA)
- **Warm-up Time:** 10 seconds

## Test Procedures

### Test 1: Supply Current
- **Description:** Verify the module draws current within specification when powered
- **Setup:** Set power supply to 5.0V with 100mA current limit. Connect module VCC and GND. Leave sensor input disconnected (use internal NTC at ambient).
- **Measurement:** Measure DC current drawn from supply using DMM
- **Pass Criteria:** 2mA ≤ ISUPPLY ≤ 15mA
- **Failure Action:** FAIL — Record measured current

### Test 2: Output Voltage at 25°C (Ambient)
- **Description:** Verify output voltage corresponds to expected value at ambient temperature (~25°C)
- **Setup:** Power supply at 5.0V. Allow module to stabilize at ambient temperature. Use the onboard NTC thermistor (no external resistance substitution).
- **Measurement:** Measure DC voltage at VOUT pin using DMM
- **Pass Criteria:** 2.40V ≤ VOUT ≤ 2.60V (corresponds to 25°C ± 3°C)
- **Failure Action:** FAIL — Record measured voltage

### Test 3: Output Voltage at Simulated 0°C
- **Description:** Verify output voltage for simulated 0°C using a precision resistance substitution
- **Setup:** Disconnect onboard NTC. Connect decade resistance box between REXT+ and REXT- pins, set to 27,280Ω (NTC resistance at 0°C per B=3950 curve).
- **Measurement:** Measure DC voltage at VOUT pin using DMM after 2 second settling
- **Pass Criteria:** 3.60V ≤ VOUT ≤ 3.90V
- **Failure Action:** FAIL — Record measured voltage

### Test 4: Output Voltage at Simulated 50°C
- **Description:** Verify output voltage for simulated 50°C using resistance substitution
- **Setup:** Set decade resistance box to 4,160Ω (NTC resistance at 50°C per B=3950 curve).
- **Measurement:** Measure DC voltage at VOUT pin using DMM after 2 second settling
- **Pass Criteria:** 1.30V ≤ VOUT ≤ 1.60V
- **Failure Action:** FAIL — Record measured voltage

### Test 5: Output Voltage at Simulated 100°C
- **Description:** Verify output voltage for simulated 100°C using resistance substitution
- **Setup:** Set decade resistance box to 680Ω (NTC resistance at 100°C per B=3950 curve).
- **Measurement:** Measure DC voltage at VOUT pin using DMM after 2 second settling
- **Pass Criteria:** 0.30V ≤ VOUT ≤ 0.55V
- **Failure Action:** FAIL — Record measured voltage

### Test 6: Output Drive Capability
- **Description:** Verify the output can source at least 1mA without voltage deviation
- **Setup:** Power supply at 5.0V. Use onboard NTC at ambient. Connect SMU to VOUT in current sink mode, drawing 1mA.
- **Measurement:** Measure DC voltage at VOUT pin using DMM while SMU sinks 1mA
- **Pass Criteria:** 2.35V ≤ VOUT ≤ 2.65V (same as ambient ± slightly wider tolerance for load)
- **Failure Action:** FAIL — Record measured voltage

## Test Sequence Notes
- Test 1 should be performed first to verify the module is functional before other tests
- Tests 3, 4, and 5 require disconnecting the onboard NTC and connecting the decade box — perform them sequentially to minimize reconnections
- After Tests 3–5, reconnect the onboard NTC for Test 6
- Allow 2 seconds settling time after each resistance change

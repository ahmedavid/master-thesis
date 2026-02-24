# Test Description: BLDC-MC200 End-of-Line Test

## Device Under Test
- **Device:** BLDC-MC200
- **Category:** Brushless DC Motor Controller
- **Description:** 3-phase BLDC motor controller module with integrated MOSFET half-bridges for motors up to 200W

## Test Equipment Required
- Digital Multimeter (DMM) — quiescent current and DC voltage measurements
- Oscilloscope — PWM output waveform, frequency, and duty cycle verification
- DC Power Supply — provide adjustable input voltage (12–24V) to DUT
- Electronic Load — simulate motor winding load for overcurrent protection testing
- Signal Generator — provide analog speed command voltage (0–5V) and PWM input signal
- Frequency Counter — tachometer output frequency measurement

## Test Conditions
- **Ambient Temperature:** 25°C +/- 5°C
- **Input Power:** DC 24V nominal (from bench power supply, current limit 12A)
- **Warm-up Time:** 15 seconds after enabling output

## Test Procedures

### Test 1: Quiescent Current — No Motor Connected
- **Description:** Verify the controller draws current within specification when powered but with no motor load connected
- **Setup:** Set power supply to 24.0V with 12A current limit. Leave motor output phases (U, V, W) unconnected. Apply 0V to the SPEED analog input. Enable the controller via EN pin (set high). Wait for warm-up.
- **Measurement:** Measure DC current drawn from supply using DMM in series with VCC
- **Pass Criteria:** 15mA <= IQ <= 50mA
- **Failure Action:** FAIL — Record measured current

### Test 2: PWM Output Frequency at 50% Speed Command
- **Description:** Verify that the phase output PWM switching frequency is within specification at mid-speed command
- **Setup:** Set power supply to 24.0V. Apply 2.50V to the SPEED analog input (50% speed command). Simulate Hall sensor commutation by driving HALL_A, HALL_B, HALL_C with a logic pattern corresponding to 1000 RPM via signal generator. Observe phase U output with oscilloscope.
- **Measurement:** Measure PWM switching frequency on phase U output using oscilloscope
- **Pass Criteria:** 18kHz <= fPWM <= 22kHz
- **Failure Action:** FAIL — Record measured frequency

### Test 3: Duty Cycle vs Analog Input Linearity — Low Speed
- **Description:** Verify PWM duty cycle corresponds to a low analog speed command voltage
- **Setup:** Set power supply to 24.0V. Apply 1.00V to the SPEED analog input (20% speed command). Simulate Hall sensor commutation at 1000 RPM. Observe phase U output with oscilloscope.
- **Measurement:** Measure PWM duty cycle on phase U output using oscilloscope
- **Pass Criteria:** 15% <= Duty Cycle <= 25%
- **Failure Action:** FAIL — Record measured duty cycle

### Test 4: Duty Cycle vs Analog Input Linearity — High Speed
- **Description:** Verify PWM duty cycle corresponds to a high analog speed command voltage
- **Setup:** Set power supply to 24.0V. Apply 4.00V to the SPEED analog input (80% speed command). Simulate Hall sensor commutation at 1000 RPM. Observe phase U output with oscilloscope.
- **Measurement:** Measure PWM duty cycle on phase U output using oscilloscope
- **Pass Criteria:** 75% <= Duty Cycle <= 85%
- **Failure Action:** FAIL — Record measured duty cycle

### Test 5: Overcurrent Protection Trip Point
- **Description:** Verify that overcurrent protection engages when phase current exceeds the threshold
- **Setup:** Set power supply to 24.0V. Apply 2.50V to the SPEED analog input. Connect electronic load across phase U and GND in constant-current mode. Gradually increase load current toward 12A.
- **Measurement:** Set electronic load to 11.0A. Wait 3 seconds for protection to engage. Measure the FAULT pin state using DMM (logic low indicates fault). Measure DC current through electronic load.
- **Pass Criteria:** FAULT pin voltage <= 0.8V (logic low, fault asserted), and measured current <= 10.5A (output limited by protection)
- **Failure Action:** FAIL — Record FAULT pin voltage and measured current

### Test 6: Undervoltage Lockout Threshold
- **Description:** Verify that the controller disables outputs when supply voltage drops below the UVLO threshold
- **Setup:** Start with power supply at 24.0V and controller operating normally. Gradually reduce input voltage toward the UVLO threshold. Apply 2.50V to the SPEED analog input.
- **Measurement:** Reduce supply voltage to 10.0V. Wait 2 seconds. Measure the FAULT pin voltage using DMM. Then increase supply to 12.5V and wait 2 seconds. Measure FAULT pin voltage again to verify recovery.
- **Pass Criteria:** At 10.0V supply: FAULT pin voltage <= 0.8V (fault asserted). At 12.5V supply: FAULT pin voltage >= 3.0V (fault cleared, normal operation)
- **Failure Action:** FAIL — Record FAULT pin voltages at both supply levels

### Test 7: Tachometer Output Verification
- **Description:** Verify that the tachometer output produces a frequency proportional to the simulated motor speed
- **Setup:** Set power supply to 24.0V. Apply 2.50V to the SPEED analog input. Simulate Hall sensor commutation corresponding to 3000 RPM (for a 4-pole motor: electrical frequency = 3000/60 * 2 = 100 Hz commutation). Connect frequency counter to TACHO output pin.
- **Measurement:** Measure frequency at TACHO output using frequency counter
- **Pass Criteria:** 90Hz <= fTACHO <= 110Hz (expected 100Hz for 3000 RPM, 4-pole motor)
- **Failure Action:** FAIL — Record measured frequency

## Test Sequence Notes
- Tests 1 through 4 and Test 7 must be performed before Tests 5 and 6 (protection tests may latch faults requiring power-cycle)
- After Test 5 (overcurrent test), power-cycle the DUT and wait 15 seconds before proceeding
- After Test 6, restore supply to 24.0V and verify normal operation before any re-test
- Disconnect electronic load before powering off the DUT
- Hall sensor simulation must be active during Tests 2, 3, 4, 5, and 7

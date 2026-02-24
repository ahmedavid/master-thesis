# Test Description: LED-DRV350 End-of-Line Test

## Device Under Test
- **Device:** LED-DRV350
- **Category:** LED Driver
- **Description:** Constant-current buck LED driver module delivering 350mA to high-power LED strings

## Test Equipment Required
- Digital Multimeter (DMM) — output current and voltage measurements
- DC Power Supply — provide adjustable input voltage (8-36V) to DUT
- Electronic Load — simulate LED string forward voltage (constant-voltage mode)
- Oscilloscope — output current ripple and dimming waveform verification
- Signal Generator — provide PWM dimming signal to DUT
- Source Measure Unit (SMU) — provide analog dimming voltage and measure enable pin

## Test Conditions
- **Ambient Temperature:** 25°C +/- 5°C
- **Input Power:** DC 24V nominal (from bench power supply, current limit 1A)
- **Warm-up Time:** 15 seconds after enabling output

## Test Procedures

### Test 1: Output Current — Full Brightness
- **Description:** Verify output current accuracy at full brightness with no dimming applied
- **Setup:** Set input supply to 24.0V with 1A current limit. Set electronic load to constant-voltage mode at 12.0V (simulating a 4-LED series string). Set analog dimming input (ADIM) to 2.5V. Ensure PWM dimming input (PWMDIM) is held high (100% duty cycle). Drive EN pin high. Wait for warm-up.
- **Measurement:** Measure DC current through the LED load using DMM in series with load return
- **Pass Criteria:** 339.5mA <= IOUT <= 360.5mA
- **Failure Action:** FAIL -- Record measured value

### Test 2: Output Current — 50% PWM Dimming
- **Description:** Verify the average output current at 50% PWM dimming duty cycle
- **Setup:** Maintain input supply at 24.0V. Keep electronic load at 12.0V constant-voltage mode. Set analog dimming to 2.5V (full). Configure signal generator to output a 1kHz square wave at 3.3V amplitude with 50% duty cycle on the PWMDIM pin.
- **Measurement:** Measure average DC current through the LED load using DMM (averaged reading)
- **Pass Criteria:** 157.5mA <= IOUT_AVG <= 192.5mA
- **Failure Action:** FAIL -- Record measured value

### Test 3: Output Current — 50% Analog Dimming
- **Description:** Verify the output current at 50% analog dimming (1.25V on ADIM pin)
- **Setup:** Maintain input supply at 24.0V. Keep electronic load at 12.0V constant-voltage mode. Set PWMDIM pin high (100% duty cycle). Set analog dimming voltage (ADIM) to 1.25V using SMU.
- **Measurement:** Measure DC current through the LED load using DMM
- **Pass Criteria:** 157.5mA <= IOUT <= 192.5mA
- **Failure Action:** FAIL -- Record measured value

### Test 4: LED Open-Circuit Protection
- **Description:** Verify that the output voltage clamps to a safe level when the LED load is disconnected (open-circuit condition)
- **Setup:** Maintain input supply at 24.0V. Set analog dimming to 2.5V, PWMDIM high, EN high. Disconnect electronic load (set to 0A in constant-current mode to simulate open circuit).
- **Measurement:** Measure DC voltage at the LED output pin (VOUT) using DMM
- **Pass Criteria:** VOUT <= 33.0V
- **Failure Action:** FAIL -- Record measured voltage

### Test 5: Input Current and Efficiency
- **Description:** Measure input power consumption and calculate efficiency at nominal operating point
- **Setup:** Set input supply to 24.0V with 1A current limit. Set electronic load to constant-voltage mode at 12.0V. Set analog dimming to 2.5V, PWMDIM high, EN high. Allow output to stabilize.
- **Measurement:** Measure input DC current from the power supply. Measure output DC current through the load. Output power = 12.0V x IOUT. Input power = 24.0V x IIN. Efficiency = POUT / PIN.
- **Pass Criteria:** IIN <= 250mA (input current within expected range for >80% efficiency)
- **Failure Action:** WARN -- Record input current and calculated efficiency

### Test 6: PWM Dimming Frequency Passthrough
- **Description:** Verify that the output current modulation follows the input PWM dimming frequency
- **Setup:** Maintain input supply at 24.0V. Set electronic load to constant-voltage mode at 12.0V. Set analog dimming to 2.5V. Configure signal generator to output a 1kHz square wave at 3.3V amplitude with 50% duty cycle on PWMDIM pin.
- **Measurement:** Using oscilloscope with current probe on LED output, measure the frequency of the output current waveform
- **Pass Criteria:** 950Hz <= FREQ_OUT <= 1050Hz
- **Failure Action:** FAIL -- Record measured frequency

## Test Sequence Notes
- Tests 1-3 verify current regulation and dimming; they may be performed in any order
- Test 4 (open-circuit protection) should be performed after current regulation tests to avoid thermal stress before precision measurements
- Test 5 (efficiency) should be performed under stable thermal conditions before Test 4
- Test 6 (PWM passthrough) requires oscilloscope and signal generator; can be performed any time after Test 1
- Allow 3 seconds settling time between dimming changes
- After Test 4, reconnect the electronic load and allow 5 seconds for the driver to resume normal regulation before any re-test

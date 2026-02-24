# Test Description: DAC12-V5 End-of-Line Test

## Device Under Test
- **Device:** DAC12-V5
- **Category:** Digital-to-Analog Converter Module
- **Description:** Single-channel 12-bit DAC with SPI interface, 0–4.096V output range, internal voltage reference, and buffered output

## Test Equipment Required
- Digital Multimeter (DMM) — output voltage and supply current measurements
- DC Power Supply — provide 5V supply to DUT with current monitoring
- Oscilloscope — settling time measurement
- Logic Analyzer — SPI bus control (SCLK, MOSI, CS, LDAC)
- Electronic Load — resistive load simulation for output loading tests

## Test Conditions
- **Ambient Temperature:** 25 deg C +/- 5 deg C
- **Input Power:** DC 5.0V nominal (from bench power supply, current limit 100mA)
- **Warm-up Time:** 15 seconds after power-on to allow internal reference to stabilize

## Test Procedures

### Test 1: Supply Current — Idle
- **Description:** Verify quiescent supply current with DAC in idle state (no code written, output at power-on default)
- **Setup:** Set power supply to 5.0V with 100mA current limit. Enable output. Do not send any SPI commands. Wait for warm-up.
- **Measurement:** Measure DC current drawn from the 5V supply using DMM in series (or supply current readback)
- **Pass Criteria:** 0.5mA <= IDD <= 3.0mA
- **Failure Action:** FAIL — Record measured current

### Test 2: Supply Current — Mid-Scale Output
- **Description:** Verify supply current when DAC is actively driving mid-scale output (code 0x800) into no load
- **Setup:** Write code 0x800 to DAC via SPI. Assert LDAC low then high to update output. No load connected.
- **Measurement:** Measure DC supply current using DMM after 1 second settling
- **Pass Criteria:** 0.8mA <= IDD <= 4.0mA
- **Failure Action:** FAIL — Record measured current

### Test 3: Zero-Scale Output Accuracy
- **Description:** Verify output voltage at DAC code 0x000 is near 0V
- **Setup:** Write code 0x000 to DAC via SPI. Assert LDAC to update output. No external load.
- **Measurement:** Measure DC voltage at VOUT pin using DMM
- **Pass Criteria:** -0.005V <= VOUT <= 0.010V
- **Failure Action:** FAIL — Record measured voltage

### Test 4: Mid-Scale Output Accuracy
- **Description:** Verify output voltage at DAC code 0x800 (2048) is within specification of the ideal 2.048V
- **Setup:** Write code 0x800 to DAC via SPI. Assert LDAC to update output. No external load.
- **Measurement:** Measure DC voltage at VOUT pin using DMM
- **Pass Criteria:** 2.038V <= VOUT <= 2.058V
- **Failure Action:** FAIL — Record measured voltage

### Test 5: Full-Scale Output Accuracy
- **Description:** Verify output voltage at DAC code 0xFFF (4095) is within specification of the ideal 4.095V
- **Setup:** Write code 0xFFF to DAC via SPI. Assert LDAC to update output. No external load.
- **Measurement:** Measure DC voltage at VOUT pin using DMM
- **Pass Criteria:** 4.085V <= VOUT <= 4.105V
- **Failure Action:** FAIL — Record measured voltage

### Test 6: Output Load Regulation
- **Description:** Verify output voltage stability when a 2kohm load is applied at mid-scale output
- **Setup:** Write code 0x800 to DAC via SPI. Assert LDAC to update output. First measure VOUT with no load, then set electronic load to sink approximately 1mA (equivalent to 2kohm at ~2.048V) and measure VOUT again.
- **Measurement:** Measure VOUT unloaded and VOUT loaded using DMM. The difference should be within specification.
- **Pass Criteria:** VOUT loaded >= 2.028V and VOUT loaded <= 2.058V (less than 20mV drop from no-load)
- **Failure Action:** FAIL — Record both voltage readings

### Test 7: Settling Time Verification
- **Description:** Verify the output settles within the specified time after a full-scale code step (0x000 to 0xFFF)
- **Setup:** Write code 0x000 to DAC via SPI and assert LDAC. Configure oscilloscope to trigger on rising edge at VOUT, set appropriate timebase (5 us/div). Then write code 0xFFF and assert LDAC.
- **Measurement:** Measure rise time of VOUT from 10% to 90% of final value using oscilloscope
- **Pass Criteria:** Rise time <= 12 us
- **Failure Action:** FAIL — Record measured rise time

## Test Sequence Notes
- Tests 1 and 2 should be performed first to verify the DUT is drawing reasonable supply current before output testing
- Tests 3–5 are output accuracy tests and should be performed in ascending code order
- Test 6 requires the electronic load and should be run after confirming mid-scale accuracy in Test 4
- Test 7 uses the oscilloscope and should be performed last as it involves rapid code transitions
- Allow at least 500ms between SPI writes and voltage measurements for output settling
- After all tests, set DAC code to 0x000 and disable the power supply

# Test Description: IOX-16CH End-of-Line Test

## Device Under Test
- **Device:** IOX-16CH
- **Category:** Digital I/O Expander
- **Description:** 16-channel I2C-controlled bidirectional digital I/O expander with interrupt output, organized as two 8-bit ports

## Test Equipment Required
- Digital Multimeter (DMM) — voltage and current measurements
- DC Power Supply — provide 5V supply to DUT
- Logic Analyzer — I2C bus monitoring and digital state verification
- Source Measure Unit (SMU) — precision current load for output drive testing

## Test Conditions
- **Ambient Temperature:** 25°C ± 5°C
- **Input Power:** DC 5.0V (from bench power supply, current limit 100mA)
- **Warm-up Time:** 5 seconds after enabling supply
- **I2C Address:** 0x20 (A0 = A1 = A2 = low)

## Test Procedures

### Test 1: Supply Current — Idle
- **Description:** Verify quiescent supply current with all pins configured as inputs (default power-on state)
- **Setup:** Set power supply to 5.0V with 100mA current limit. A0, A1, A2 tied to GND. I2C bus idle (SDA and SCL pulled high via 4.7kohm resistors). All I/O pins floating (internal pull-ups active).
- **Measurement:** Measure DC current drawn from supply using DMM
- **Pass Criteria:** 1µA ≤ ICC ≤ 100µA
- **Failure Action:** FAIL — Record measured current

### Test 2: I2C Communication Verification
- **Description:** Verify the device responds to I2C commands by writing a value to an output register and reading it back
- **Setup:** Power supply at 5.0V. Send I2C write command to address 0x20, output register 0x12 (GPIOA), with data byte 0xA5. Then read back register 0x12.
- **Measurement:** Read register 0x12 via I2C and verify returned data matches written value
- **Pass Criteria:** Read-back value equals 0xA5 (165 decimal)
- **Failure Action:** FAIL — Record read-back value

### Test 3: Output High Voltage Level
- **Description:** Verify output pin voltage when configured as output and driven high
- **Setup:** Configure Port A pin 0 (PA0) as output via I2C (write 0x00 to direction register 0x00, then write 0x01 to output register 0x12). No external load.
- **Measurement:** Measure DC voltage at PA0 pin using DMM
- **Pass Criteria:** 4.0V ≤ VOH ≤ 5.0V
- **Failure Action:** FAIL — Record measured voltage

### Test 4: Output Low Voltage Level
- **Description:** Verify output pin voltage when configured as output and driven low
- **Setup:** Configure Port A pin 0 (PA0) as output via I2C (write 0x00 to direction register 0x00, then write 0x00 to output register 0x12). No external load.
- **Measurement:** Measure DC voltage at PA0 pin using DMM
- **Pass Criteria:** 0.0V ≤ VOL ≤ 0.4V
- **Failure Action:** FAIL — Record measured voltage

### Test 5: Output Sink Current Capability
- **Description:** Verify output pin can sink 20mA while maintaining valid low voltage
- **Setup:** Configure PA0 as output driven low. Connect SMU to PA0 configured to source +3.3V through a series measurement. Set SMU current limit to 25mA.
- **Measurement:** Measure DC voltage at PA0 while sinking 20mA using DMM
- **Pass Criteria:** VOL ≤ 0.6V at 20mA sink current
- **Failure Action:** FAIL — Record measured voltage

### Test 6: Interrupt Functionality
- **Description:** Verify the INT pin asserts low when a configured input pin changes state
- **Setup:** Configure PA0 as input with interrupt-on-change enabled via I2C (write to interrupt enable register 0x04, value 0x01). Ensure INT pin has external 10kohm pull-up to VCC. Measure INT pin voltage (should be high). Then drive PA0 externally from high to low using SMU.
- **Measurement:** After driving PA0 low, measure INT pin voltage using DMM. INT should assert low indicating an input change event.
- **Pass Criteria:** V_INT ≤ 0.4V (interrupt asserted)
- **Failure Action:** FAIL — Record INT pin voltage

## Test Sequence Notes
- Test 1 must be performed first with default power-on configuration
- Tests 2–5 use PA0 only; in production, test all 16 channels sequentially
- After Test 5, remove SMU load before proceeding to Test 6
- Test 6 requires clearing the interrupt (by reading the interrupt capture register) before configuring new interrupt conditions
- I2C clock frequency: 100kHz (standard mode) for all tests

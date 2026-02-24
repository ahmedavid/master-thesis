# Test Description: LBC-4V2 End-of-Line Test

## Device Under Test
- **Device:** LBC-4V2
- **Category:** Battery Charger
- **Description:** Single-cell lithium-ion/lithium-polymer battery charger IC with CC/CV charge profile, 1A programmable charge current, and status indication outputs

## Test Equipment Required
- Digital Multimeter (DMM) — voltage, current, and pin-state measurements
- Source Measure Unit (SMU) — simulate battery at controlled voltage while sinking/sourcing current
- DC Power Supply — provide 5V USB-equivalent input to DUT (adjustable for undervoltage test)
- Electronic Load — supplemental current sinking for charge-current verification

## Test Conditions
- **Ambient Temperature:** 25°C +/- 5°C
- **Input Power:** DC 5.0V nominal (from bench power supply, current limit 1.5A)
- **Warm-up Time:** 10 seconds after enabling input power with no battery connected

## Test Procedures

### Test 1: No-Battery Quiescent Current
- **Description:** Verify quiescent supply current when no battery is connected to the output
- **Setup:** Set input supply to 5.0V with 1.5A current limit. Leave the BAT output pin open (no battery or load connected). PROG pin connected with a 1.0k resistor to GND to program 1A charge current. Enable DUT input power.
- **Measurement:** Measure DC current drawn from the input supply using DMM in series with VIN
- **Pass Criteria:** IQ <= 1.5mA
- **Failure Action:** FAIL — Record measured quiescent current

### Test 2: Constant-Current Mode Verification
- **Description:** Verify that the charger delivers the programmed constant-current charge rate when the battery voltage is below the CV regulation threshold
- **Setup:** Set input supply to 5.0V with 1.5A current limit. Configure SMU to simulate a depleted battery by clamping the BAT pin at 3.0V (well below the 4.2V CV threshold). PROG resistor = 1.0k for 1A charge current.
- **Measurement:** Measure DC current flowing into the simulated battery at the BAT pin using the SMU current readback. Allow 2 seconds settling time after connection.
- **Pass Criteria:** 0.90A <= IBAT <= 1.10A
- **Failure Action:** FAIL — Record measured charge current

### Test 3: Constant-Voltage Mode Verification
- **Description:** Verify that the charger regulates the output voltage to 4.20V when the battery approaches full charge
- **Setup:** Set input supply to 5.0V with 1.5A current limit. Configure SMU to simulate a nearly-full battery at 4.10V. The charger should transition to CV mode and clamp the BAT pin voltage to 4.20V.
- **Measurement:** Measure DC voltage at the BAT output pin using DMM. Allow 3 seconds settling time for loop stabilization.
- **Pass Criteria:** 4.179V <= VBAT <= 4.221V (4.20V +/- 1%)
- **Failure Action:** FAIL — Record measured BAT voltage

### Test 4: Charge Termination Detection
- **Description:** Verify that the charger correctly detects end-of-charge when the current in CV mode drops below the termination threshold (50mA)
- **Setup:** Set input supply to 5.0V with 1.5A current limit. Configure SMU to clamp the BAT pin at 4.20V. Use the electronic load to draw a small current such that the net charge current flowing from the charger falls below 50mA (set SMU to sink only 30mA).
- **Measurement:** Wait 5 seconds for the termination comparator to trigger. Measure the DONE pin voltage using DMM (open-drain output with 100k external pull-up to VIN). A low voltage indicates charge-complete assertion.
- **Pass Criteria:** V_DONE <= 0.4V (logic low, DONE asserted)
- **Failure Action:** FAIL — Record DONE pin voltage

### Test 5: CHRG Status Pin During Active Charging
- **Description:** Verify that the CHRG status output asserts low during active charging
- **Setup:** Set input supply to 5.0V with 1.5A current limit. Configure SMU to simulate battery at 3.5V to ensure active CC charging. CHRG pin has a 100k external pull-up resistor to VIN.
- **Measurement:** Measure the CHRG pin voltage using DMM after 2 seconds settling. A low voltage indicates the charger is actively charging.
- **Pass Criteria:** V_CHRG <= 0.4V (logic low, CHRG asserted)
- **Failure Action:** FAIL — Record CHRG pin voltage

### Test 6: Input Undervoltage Behavior
- **Description:** Verify that the charger ceases charging or significantly reduces charge current when the input voltage drops below the minimum operating threshold
- **Setup:** Configure SMU to simulate battery at 3.5V. Reduce input power supply voltage from 5.0V down to 4.0V (below the UVLO threshold of approximately 4.35V). Allow 2 seconds settling.
- **Measurement:** Measure DC current flowing into the simulated battery at the BAT pin using SMU current readback. Also measure the CHRG pin voltage to confirm charging has stopped.
- **Pass Criteria:** IBAT <= 50mA (charging effectively ceased) and V_CHRG >= 4.0V (CHRG de-asserted, pulled high by external resistor)
- **Failure Action:** FAIL — Record measured charge current and CHRG pin voltage

## Test Sequence Notes
- Tests 1-5 must be performed before Test 6 (undervoltage test alters the input supply setting)
- Allow 2 seconds settling time between configuration changes for control loop stabilization
- After Test 6, restore input supply to 5.0V and wait 5 seconds before any re-test
- The SMU must be configured in voltage-clamp mode to properly simulate a battery at the BAT pin
- Ensure PROG resistor (1.0k to GND) is installed on the DUT before testing; this programs the 1A charge current

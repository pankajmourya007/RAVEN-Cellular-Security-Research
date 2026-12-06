# Lesson 02: RF Test Equipment, Antennas, and Shielding

## 1. Learning Objectives

Learners will identify common RF test instruments and their roles, explain antenna and measurement fundamentals, describe conducted and radiated test arrangements, and select safe shielding and attenuation practices for authorized telecom labs.

## 2. Introduction

RF testing requires more than a signal source and receiver. Instruments must be calibrated and connected safely, antennas must be suitable for the band and environment, and unwanted emissions must be controlled. Shielded enclosures and conducted connections reduce the chance of interference or unauthorized reception, but they must be validated rather than assumed effective. This lesson emphasizes safe bench design and does not provide procedures for monitoring public cellular traffic.

## 3. Technical Explanation

Common instruments include spectrum analyzers for frequency-domain measurements, signal generators for controlled test stimuli, vector signal analyzers for modulated waveform analysis, power meters for calibrated power measurement, vector network analyzers for impedance and S-parameter characterization, and attenuators, filters, couplers, and loads for signal conditioning. Each instrument has limits for frequency range, dynamic range, resolution bandwidth, noise floor, input power, and calibration uncertainty.

An antenna converts guided RF energy into electromagnetic fields and vice versa. Gain is directional relative to a reference; polarization, impedance match, bandwidth, placement, and near-field coupling affect results. Antenna gain does not create energy, but can concentrate it directionally. Coaxial and conducted tests reduce radiated exposure, while radiated tests require a controlled, approved environment.

Shielding attenuates electromagnetic leakage through conductive boundaries, seams, apertures, filters, and cable penetrations. Shielding effectiveness varies by frequency, construction, closure, and test setup. A shielded enclosure is not automatically a certified anechoic chamber or a legal safe harbor. Conducted setups use cables, attenuators, DC blocks where appropriate, and rated terminations to constrain energy. Always verify instrument maximum input and use appropriate attenuation before connecting sources.

## 4. Internal Working

In a conducted bench setup, a calibrated source connects through attenuation and optional filtering/coupling to a device under test; the output is measured with a receiver or analyzer and terminated safely. In a radiated setup, antennas and the device under test are placed in a controlled chamber with defined geometry and calibrated references. Shielding reduces external coupling, but operators verify leakage using approved methods and maintain interlocks and access rules. Calibration records and uncertainty budgets make measurements reproducible.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SRC[Authorized signal generator] --> ATT[Rated attenuator / filter]
  ATT --> DUT[Device under test]
  DUT --> COUP[Coupler / protected measurement path]
  COUP --> ANA[Spectrum or vector analyzer]
  DUT --> LOAD[Rated termination / dummy load]
  ENC[Shielded enclosure with filtered feedthroughs] -. contains .-> DUT
  ANT[External antenna] -. only in approved radiated test .-> CHAM[Verified shielded chamber]
  CHAM --> SAFE[Controlled access and RF verification]
```

## 6. Protocols Involved

RF instruments measure electrical or electromagnetic properties; they do not themselves implement 5G protocols. Measurements may be compared with 3GPP NR radio requirements, including TS 38.104 for base-station radio transmission/reception and TS 38.101 for UE radio transmission/reception requirements. Instrument methods, tolerances, and regulatory limits depend on test purpose and jurisdiction. Use current normative versions and approved test plans.

## 7. Hardware Involved

Equipment may include signal generators, spectrum/vector analyzers, power meters, vector network analyzers, RF switches, directional couplers, fixed/programmable attenuators, filters, coaxial cables, rated loads, antennas, shielding boxes, and test chambers. Use compatible connectors and power ratings. Inspect cables and enclosure seals; use calibrated equipment and maintain safety interlocks. Do not improvise high-power connections.

## 8. Software and Tools

Vendor instrument software and remote-control APIs can automate measurement in a private lab. Use role-based access, approved scripts, and explicit output limits. Store calibration certificates and measurement metadata alongside results. Do not automate emissions outside the test plan or connect instruments to public networks for spectrum probing. If a software-controlled source is used, verify output state with independent hardware controls.

## 9. Real-World Applications

RF test equipment supports receiver sensitivity and selectivity tests, transmitter quality and emissions characterization, antenna matching, coexistence studies, production validation, and standards conformance. Shielding enables repeatable measurements and protects other spectrum users from lab emissions. Proper bench design also prevents damage to expensive analyzers and devices under test.

## 10. Security Risks

Risks include unintended emissions, excessive power at instrument inputs, equipment damage, inaccurate results from poor calibration, shield leakage, compromised automation scripts, and unauthorized access to test data. Antenna use outside a controlled environment can expose private signals or interfere with services. Shielding gaps, open doors, and unfiltered feedthroughs can undermine containment.

## 11. Detection and Defense

Before testing, review authorization, band, power, duty cycle, and containment; prefer conducted setups and rated dummy loads. Verify calibration and connector/power ratings, use fixed attenuation to protect sensitive inputs, and independently confirm source output state. Keep chamber doors interlocked, document shielding verification, control access, and use approved monitoring for leakage. Maintain equipment inventories, patch automation hosts, review scripts, and store results securely.

## 12. Practical Lab

**Objective:** Design and review a safe conducted RF measurement chain using a block diagram and equipment specifications—without radiating a signal.

- **Required hardware:** Computer only for the planning exercise; optional disconnected RF components for visual identification.
- **Required software:** Spreadsheet or diagram tool; manufacturer datasheets and calibration examples.
- **Architecture:** Follow the conducted path in Section 5, with a source, attenuation, DUT, measurement port, and rated termination.
- **Setup requirements:** Do not power an RF source. If physical bench inspection is authorized, leave equipment off and outputs terminated; no antenna is attached.
- **Safe instructions:** From fictional datasheets, check source maximum output, analyzer maximum input, attenuator rating, cable/connector range, and termination rating. Calculate a paper-only safe input budget with margin, then annotate shielding and authorization checks. Do not perform live RF transmission, connect unknown sources, or test outside a shielded/conducted authorized environment.
- **Expected output:** A reviewed block diagram, input-power safety table, and checklist of calibration, containment, and authorization controls.
- **Analysis questions:** Why should attenuation be checked before connecting a source? What limits shielding effectiveness? What do antenna gain and polarization change? Why does a shielded box not independently establish legal authorization?
- **Troubleshooting:** If a datasheet lacks a maximum input or power rating, mark the configuration unsafe and do not connect equipment. If shield integrity is unverified, do not use a radiated setup.
- **Security lessons learned:** Safe RF work depends on containment, rated components, calibrated instruments, independent output controls, and authorization.

## 13. Example Scenarios

A lab plans to compare two antenna designs but discovers that its enclosure has an unfiltered cable penetration and no current leakage verification. The team cancels radiated testing, switches to a paper review and conducted measurements using a rated load, and schedules enclosure validation before any future emissions.

## 14. Important Terminology

Spectrum analyzer, vector signal analyzer, signal generator, power meter, VNA, attenuation, insertion loss, S-parameters, antenna gain, polarization, impedance match, conducted test, radiated test, shielding effectiveness, feedthrough, and dummy load.

## 15. Research References

- 3GPP TS 38.104, *NR; Base Station (BS) radio transmission and reception*: https://www.3gpp.org/dynareport/38104.htm
- 3GPP TS 38.101-1, *NR; User Equipment (UE) radio transmission and reception; Range 1 standalone*: https://www.3gpp.org/dynareport/38101-1.htm
- NIST, *Electromagnetic Compatibility and Interference resources*: https://www.nist.gov/ctl/electromagnetic-compatibility
- National spectrum regulator rules and laboratory safety requirements for the applicable jurisdiction (consult current official publications).
- Instrument manufacturers' current operating manuals, maximum input specifications, and calibration documentation.

## 16. Interview Questions

1. What is the difference between conducted and radiated RF testing?
2. Which instrument and setup would you use to characterize frequency-domain emissions?
3. Why must analyzer input limits be checked before connecting a source?
4. What factors can reduce real-world shielding effectiveness?

## 17. Knowledge Check

1. Does a shielded enclosure guarantee zero leakage? **Answer:** No; shielding effectiveness depends on construction, seams, penetrations, frequency, and verification.
2. Should an unknown RF source be connected directly to a spectrum analyzer? **Answer:** No; verify ratings and use appropriate attenuation and protection.
3. Does antenna gain authorize transmission? **Answer:** No; legal and institutional authorization is separate from equipment capability.

## 18. Summary

RF test instruments, antennas, and shielding enable controlled, repeatable telecom measurements when used within ratings and authorization. Conducted setups and dummy loads reduce emissions; shielded radiated testing requires verified containment. Calibration, safe power budgeting, and careful handling protect people, equipment, and spectrum users.
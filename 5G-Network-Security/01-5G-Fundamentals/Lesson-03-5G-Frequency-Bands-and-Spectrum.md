# Lesson 03: 5G Frequency Bands and Spectrum

## 1. Learning Objectives

Learners will explain how spectrum supports NR radio access, distinguish frequency range terminology from a licensed band, describe propagation and capacity trade-offs, and identify the standards and regulatory sources needed to assess a deployment.

## 2. Introduction

Radio spectrum is a regulated resource used by wireless systems. 5G New Radio (NR) operates in bands defined by 3GPP, but the availability and licensing of a band are determined by national or regional regulators. Therefore, a band supported by the standard or a device is not necessarily authorized, deployed, or available in every country.

## 3. Technical Explanation

3GPP groups NR operation into Frequency Range 1 (FR1) and Frequency Range 2 (FR2), with exact frequency limits and supported bands defined by the applicable release of the standards. Older educational material often calls FR1 “sub-6 GHz” and FR2 “millimeter wave”; these are informal shorthand and should not replace standards definitions. A specific NR band has a standardized band identifier (for example, an `n`-prefixed band designation) and defined uplink/downlink arrangements or duplex behavior.

Lower frequencies generally offer broader coverage and better propagation through obstacles, subject to environment, antenna, and deployment. Higher frequencies can provide wider channel bandwidth and high capacity over shorter or more obstructed paths, often requiring denser sites and careful beam management. Actual service depends on channel bandwidth, spectrum assignment, radio configuration, power limits, propagation, interference, and device capability. Spectrum bands do not themselves guarantee a data rate or coverage radius.

NR supports paired spectrum for Frequency Division Duplex (FDD) and unpaired spectrum for Time Division Duplex (TDD), among other configurations described by standards. TDD systems require coordinated uplink/downlink timing; coexistence and synchronization can be significant engineering concerns.

## 4. Internal Working

The network and UE must support a compatible NR band and channel configuration. The gNB transmits synchronization and system information within configured resources; UEs search and evaluate supported cells. Scheduling assigns radio resources in time and frequency, while modulation, coding, multiple-input multiple-output (MIMO), and beamforming influence link performance. Security research should treat spectrum observation as measurement of radio energy and protocol behavior—not as authorization to decode, monitor, or identify subscribers.

## 5. Architecture Diagram

```mermaid
flowchart LR
  REG[Regulator: allocation and license conditions] --> OP[Operator: authorized spectrum holdings]
  OP --> CFG[Radio planning and NR band/channel configuration]
  CFG --> GNB[gNB radio and antenna system]
  UE[UE: supported bands and RF capabilities] <-->|NR channel within configured band| GNB
  GNB --> CORE[5G Core]
  LAB[Isolated lab: conducted/shielded or simulation] -. safe research only .-> MEAS[Authorized RF measurement]
```

## 6. Protocols Involved

NR radio procedures and capability signaling are specified across the 3GPP TS 38-series. TS 38.101 describes UE radio transmission and reception requirements, including band support; TS 38.104 specifies base-station radio transmission and reception; TS 38.300 provides an overall NR/NG-RAN description. National allocations and license conditions are separate regulatory matters and are not established by 3GPP.

## 7. Hardware Involved

Commercial gNB radio units, antennas, filters, and UE RF front ends support specific bands. Spectrum analyzers and calibrated receivers can measure authorized emissions; RF signal generators are used for controlled conducted tests. Shielded enclosures, attenuators, dummy loads, and conducted connections reduce the risk of radiating outside a lab. Hardware capability and legal authorization are separate requirements.

## 8. Software and Tools

Use official 3GPP band tables and local regulator publications for band definitions and authorizations. RF planning software can model coverage and interference when properly configured. GNU Radio and SDR tools may be used for benign, non-radiating baseband demonstrations or conducted tests with appropriate authorization and containment. Offline plots and synthetic channel models are suitable for introductory work.

## 9. Real-World Applications

Operators combine bands to balance coverage, capacity, and indoor service. A deployment may use low-band coverage, mid-band capacity, and localized high-band capacity, but the exact mix varies by jurisdiction and operator. Private networks use only spectrum rights and equipment permitted by the relevant regulator.

## 10. Security Risks

RF exposure may reveal that a transmitter is active, and poorly planned deployments may suffer interference or denial of service. Unauthorized transmitters can disrupt licensed services and create safety and legal risks. Misconfigured power, synchronization, or frequency parameters can affect neighboring systems. Spectrum data should not be misrepresented as subscriber identification or precise location evidence.

## 11. Detection and Defense

Operators use spectrum monitoring, interference reports, radio performance counters, and coordinated engineering procedures to investigate abnormal RF conditions. Defenses include configuration control, emission compliance testing, secure management interfaces, site access controls, and regulator coordination. Preserve measurement metadata (instrument, calibration, antenna, time, location authorization, and configuration) for reproducibility.

## 12. Practical Lab

**Objective:** Compare hypothetical FR1 and FR2-style propagation and capacity trade-offs without transmitting.

- **Required hardware:** Computer only; no RF device is required.
- **Required software:** Spreadsheet or plotting tool; optional offline standards documents.
- **Architecture:** Use the diagram in Section 5; lab activity remains a paper/model exercise.
- **Setup requirements:** Use synthetic values and no live RF capture. Do not select real operator frequencies for transmission.
- **Safe instructions:** Create two hypothetical links with different carrier frequencies and equalized assumptions. Record which assumptions affect path loss, blockage, antenna gain, channel bandwidth, and site density. Consult standards/regulatory sources for actual band allocation rather than inventing a deployment.
- **Expected output:** A short comparison table identifying trade-offs and assumptions, with no claimed universal coverage figures.
- **Analysis questions:** Why is a band designation not a license? Why can frequency alone not predict throughput? Which measurements require calibrated equipment?
- **Troubleshooting:** Ensure the model identifies its propagation assumptions and units. Do not treat illustrative values as engineering planning results.
- **Security lessons learned:** RF experimentation requires authorization and containment; spectrum measurements do not identify a subscriber and must be interpreted within a lawful, documented scope.

## 13. Example Scenarios

A regulator authorizes an operator to use a defined band under specified conditions. The operator configures compatible gNBs and UEs, then validates emissions and coverage. Another operator in a different jurisdiction may use a different allocation, even if the same NR band exists in 3GPP specifications.

## 14. Important Terminology

FR1, FR2, NR band, FDD, TDD, channel bandwidth, carrier frequency, spectrum allocation, license, MIMO, beamforming, and RF front end. “Sub-6 GHz” and “millimeter wave” are common but imprecise shorthand; use the relevant specification's defined terms.

## 15. Research References

- 3GPP TS 38.101-1, *NR; User Equipment (UE) radio transmission and reception; Part 1: Range 1 Standalone*: https://www.3gpp.org/dynareport/38101-1.htm
- 3GPP TS 38.101-2, *NR; User Equipment (UE) radio transmission and reception; Part 2: Range 2 Standalone*: https://www.3gpp.org/dynareport/38101-2.htm
- 3GPP TS 38.104, *NR; Base Station (BS) radio transmission and reception*: https://www.3gpp.org/dynareport/38104.htm
- 3GPP TS 38.300, *NR; NR and NG-RAN Overall description; Stage-2*: https://www.3gpp.org/dynareport/38300.htm
- 3GPP TS 38-series specifications index: https://www.3gpp.org/dynareport/38-series.htm
- International Telecommunication Union, Radio Regulations and spectrum resources: https://www.itu.int/en/ITU-R/Pages/default.aspx

## 16. Interview Questions

1. What is the distinction between an NR band definition and a national spectrum license?
2. Why can higher-frequency deployments require denser site planning?
3. What differs between FDD and TDD at a high level?
4. Which standards specify UE and base-station RF requirements?

## 17. Knowledge Check

1. Does 3GPP standardization authorize a person to transmit in a band? **Answer:** No; regulatory authorization is separate.
2. Does FR2 inherently guarantee a higher user data rate? **Answer:** No; throughput depends on bandwidth, signal conditions, configuration, and other factors.
3. Can an RF energy measurement alone identify a subscriber? **Answer:** No.

## 18. Summary

NR uses standardized bands and radio configurations, while regulators govern local spectrum rights. Frequency affects propagation and engineering trade-offs, but does not independently determine coverage, throughput, or security. Safe research uses simulations, conducted tests, or appropriately shielded and authorized equipment.
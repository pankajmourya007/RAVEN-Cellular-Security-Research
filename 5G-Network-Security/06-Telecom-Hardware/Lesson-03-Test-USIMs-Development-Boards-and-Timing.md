# Lesson 03: Test USIMs, Development Boards, and Timing

## 1. Learning Objectives

Learners will distinguish test USIM profiles from production subscriptions, identify safe development-board use, explain why timing and frequency references matter in telecom labs, and design a synthetic, isolated exercise that protects credentials and prevents unintended RF transmission.

## 2. Introduction

Test USIMs and development platforms support controlled interoperability and protocol research. They also carry sensitive credential material and may be capable of accessing real networks if configured or connected carelessly. Labs should use operator-approved test profiles, fabricated credentials where supported, explicit isolation, and documented RF controls. This lesson does not teach extracting, cloning, or using real subscriber credentials.

## 3. Technical Explanation

A USIM test profile can contain an identity and authentication material provisioned to a corresponding private test network. Even test credentials should be treated as secrets: restrict access, avoid logging them, and revoke or rotate profiles after use. A test profile is not interchangeable with a commercial subscription and should be used only under the profile issuer's authorization. Development boards can combine a modem, application processor, debug interfaces, and RF front end; interfaces such as UART, USB, JTAG, or test headers may expose sensitive state and must be secured.

Telecom measurements depend on frequency and time references. A local oscillator establishes frequency; sample clocks and timestamps affect measurements; and distributed systems may require synchronized clocks for event correlation. References can include temperature-compensated or oven-controlled oscillators, GNSS-disciplined references, or laboratory standards. Holdover, drift, phase noise, cable delay, and configuration all affect results. GNSS references can be vulnerable or unavailable indoors, and their presence does not establish trusted time without validation.

Separate the roles of frequency accuracy, phase coherence, and wall-clock synchronization. A clock suitable for event timestamps may not meet a radio measurement requirement; a frequency reference suitable for a bench may not provide authenticated time. Record reference source, lock state, uncertainty, calibration, and holdover status.

## 4. Internal Working

The lab administrator provisions a test profile in a dedicated isolated environment and distributes it only to authorized participants through controlled channels. The development board is configured with debug access limited to required interfaces and with RF disabled, terminated, or confined to an approved setup. The system obtains timing from the documented reference and records synchronization status. Test results are tagged with profile version, board firmware, clock source, and uncertainty. At the end, credentials are revoked or securely retained according to lab policy, and sensitive data is removed from logs and images.

## 5. Architecture Diagram

```mermaid
flowchart LR
  ADMIN[Authorized lab administrator] -->|Provision test-only profile| USIM[Test USIM / eUICC profile]
  USIM --> BOARD[Development board / modem]
  BOARD --> HOST[Isolated host]
  REF[Documented timing reference] --> BOARD
  REF --> HOST
  BOARD -. RF disabled, terminated, or approved containment .-> RF[No public-network radiation]
  HOST --> LOG[Redacted test logs and measurement metadata]
  LOG --> RET[Controlled retention / profile revocation]
```

## 6. Protocols Involved

USIM application behavior is specified in 3GPP TS 31.102, with 5G security and authentication in TS 33.501 and system procedures in TS 23.501/23.502. Radio behavior may refer to 3GPP TS 38-series specifications. Timing interfaces and performance requirements depend on the board, radio system, and test objective; consult vendor documentation and applicable standards. This lesson does not describe credential commands or extraction procedures.

## 7. Hardware Involved

Possible equipment includes a test USIM or eUICC, modem/development board, isolated host, secure profile-management system, frequency/time reference, calibrated cable/attenuator, and dummy load or verified shielding when RF tests are explicitly authorized. Keep debug adapters controlled. No production SIM, live carrier connection, or public cellular antenna is required.

## 8. Software and Tools

Use vendor-supported board utilities, access-controlled profile-management tools, local logging with redaction, and offline analysis. Use only vendor-issued or lab-approved test profiles. Avoid SIM readers or tools used to extract credentials, and never store secret values in scripts, source control, screenshots, or shared tickets. Isolate management interfaces and apply firmware updates from trusted sources.

## 9. Real-World Applications

Test profiles and boards support modem integration, protocol conformance, private-network interoperability, device certification, and timing validation. Accurate references help compare measurements across equipment and correlate logs. Controlled profiles allow repeatable tests without exposing customer subscriptions or disrupting commercial services.

## 10. Security Risks

Risks include leaked test keys, accidental connection to a commercial network, insecure debug ports, unsigned or outdated firmware, profile reuse beyond scope, untrusted timing inputs, and unintended RF emissions. Timing spoofing or drift can distort event ordering and measurement results. Test credentials may be abused if they share parameters with production systems; governance should ensure strict separation.

## 11. Detection and Defense

Use dedicated test-only credential domains and profile lifetimes; inventory, authorize, and revoke profiles; disable unneeded debug interfaces; secure firmware and host access; and redact credentials from logs. Physically isolate the bench, disable or terminate RF outputs, and verify network routes cannot reach public carrier systems. Monitor clock lock/holdover and compare against an independent reference. Document calibration and investigate unexpected timing or registration behavior.

## 12. Practical Lab

**Objective:** Create a test-profile and timing-control plan using fabricated values without programming a physical card or connecting to a network.

- **Required hardware:** Computer only; optional powered-off development board for inspection.
- **Required software:** Spreadsheet or document editor; optional vendor manuals.
- **Architecture:** Follow Section 5 with RF disabled and a paper-only profile inventory.
- **Setup requirements:** Use fictional profile label `USIM-TEST-DEMO`, dummy secret marker `[NOT A KEY]`, and synthetic clock status. No actual credential values or production profile.
- **Safe instructions:** Build an inventory with owner, authorization, purpose, allowed network, profile expiry/revocation, debug-interface status, RF state, clock source, lock state, and log-redaction plan. Review a hypothetical test run and identify missing control evidence. Do not write to a real USIM, connect a board to a carrier, extract credentials, or radiate RF.
- **Expected output:** A one-page test readiness checklist and risk register with credential, RF, debug, and timing controls.
- **Analysis questions:** Why are test credentials still sensitive? How do frequency reference, timestamps, and phase coherence differ? Why is GNSS-derived time not automatically trusted? What should happen to a test profile after use?
- **Troubleshooting:** If a proposed exercise requires a production credential, public network access, or undocumented RF output, stop and replace it with a paper-only simulation.
- **Security lessons learned:** Separate test identities from production, constrain debug and RF paths, track time quality, and revoke credentials when no longer needed.

## 13. Example Scenarios

A fictional board's event logs appear out of order after its timing reference enters holdover. The lab records the lock transition and uncertainty, avoids asserting precise event order, and repeats the test with a verified reference. The test profile is deactivated at the end and no real subscriber information is involved.

## 14. Important Terminology

Test USIM, eUICC, development board, debug interface, profile lifecycle, credential domain, oscillator, frequency reference, phase noise, clock drift, holdover, synchronization status, and calibration.

## 15. Research References

- 3GPP TS 31.102, *Characteristics of the Universal Subscriber Identity Module (USIM) application*: https://www.3gpp.org/dynareport/31102.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 38.104, *NR; Base Station (BS) radio transmission and reception*: https://www.3gpp.org/dynareport/38104.htm
- NIST, *Time and Frequency Division*: https://www.nist.gov/pml/time-and-frequency-division
- Vendor development-board security and timing manuals (use the current documentation for the specific authorized board).

## 16. Interview Questions

1. Why should test USIM credentials be isolated from production credentials?
2. Which development-board interfaces may expose sensitive state?
3. How do frequency accuracy, phase coherence, and wall-clock synchronization differ?
4. What evidence should be recorded when a timing reference enters holdover?

## 17. Knowledge Check

1. Are test USIM credentials safe to publish because they are “only for a lab”? **Answer:** No; they remain sensitive and should be controlled and revoked.
2. Does a GNSS time source automatically prove trusted, accurate time? **Answer:** No; lock, integrity, calibration, and independent validation matter.
3. Should an unapproved test board be connected to a commercial network? **Answer:** No.

## 18. Summary

Test USIMs and development boards enable controlled research when credentials, debug interfaces, timing, and RF paths are carefully managed. Use dedicated profiles, trusted documentation, explicit synchronization metadata, and isolated hardware. This lesson's exercise uses fabricated data and does not program cards or connect to live networks.
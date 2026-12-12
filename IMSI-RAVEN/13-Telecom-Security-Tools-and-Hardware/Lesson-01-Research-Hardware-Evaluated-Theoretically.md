# Lesson 01: Research Hardware Evaluated Theoretically

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Evaluate telecom research hardware by stated axes: receive bandwidth, frequency range, sample resolution, interface throughput, clock/reference quality, front-end filtering, and capability class (RX-only vs. TX-capable, boundary-marked).
2. Characterise the hardware families named in the course plan - RTL-SDR, HackRF One, USRP platforms, LimeSDR, bladeRF, RF antennas, spectrum analysers, signal generators, test SIM/USIM cards, 5G development platforms, RF shielding equipment, research workstations - by purpose and research role at class level.
3. State limitations and legal/safety considerations per class, including which classes are receive-only research instruments, which are laboratory equipment, and which are capability-boundary devices managed by institutional policy.
4. Select a least-capable sufficient tool class for a defensive research question (documentation-only reasoning).
5. Grade vendor capability claims against specification-document figures rather than marketing labels.
6. Distinguish hardware capability from protocol capability: no device changes the AKA/SUCI ceilings established in Modules 04-09.

## 2. Introduction

The course plan names thirteen hardware families. Their professional evaluation is a comparison exercise: what each class can observe, at which limits, with which governance - never an invitation to operate. Module 07 Lessons 01–02 established the physical-layer reasoning; this lesson completes the tool register across the full list, with the same evidence discipline used everywhere else: claims graded against published specifications, capabilities bounded by protocol ceilings, and transmit-capable items confined to authorised laboratory policy that this course does not teach.

## 3. Technical Background

### 3.1 Evaluation axes (normative)

- **Frequency range** (published band support).
- **Instantaneous receive bandwidth** (interface-limited in practice).
- **Sample resolution** (dynamic range).
- **Clock/reference quality** (frequency error, external reference support).
- **Front-end filtering** (aliasing exposure).
- **Duplex class** (RX-only / TX-capable - boundary marker, not a feature).
- **Interface throughput** (host link).
- **Governance needs** (none/standard/institutional for TX-capable).

### 3.2 Class register

| Family | Research purpose (class level) | Typical limits | Legal/safety notes |
| --- | --- | --- | --- |
| RTL-SDR | Low-cost passive observation; spectrum/broadcast learning | Modest bandwidth/resolution; filtering-dependent aliasing | RX-only; general use |
| HackRF One | Wider-range passive observation class | Lower resolution; half-duplex TX-capable | TX-capable: outside course use; institutional policy |
| USRP platforms | Laboratory-grade RX testbeds; reference-clocked work | Cost/complexity | TX-capable variants: authorised lab policy only |
| LimeSDR | Wider-bandwidth observation class | Interface-bound | TX-capable: as above |
| bladeRF | Wideband observation class | Calibration knowledge needed | TX-capable: as above |
| RF antennas | Frequency-selective received power | Gain/pattern/size trade-offs; placement dominates | Passive components; installation safety |
| Spectrum analysers | Calibrated power/frequency measurement; interference surveying | Cost; sweep-vs-realtime modes | Receive measurement instruments |
| Signal generators | Calibration/reference sources (laboratory) | Requires authorised environment | TX sources; shielded-lab discipline only |
| Test SIM/USIM cards | Conformance and laboratory AKA with test subscriptions | Controlled test environment | Test credentials only; no real subscriber data |
| 5G development platforms | Standards-conformance study; protocol property review | Complexity; documentation-dependent | Authorised lab context |
| RF shielding equipment | Isolation for authorised experiments | Enclosure performance spec-dependent | Safety grounding; lab policy |
| Research workstations | Offline sample analysis; documentation; evidence handling | Storage/throughput/provenance discipline | Data-handling per PIA |

*Table 1 - Hardware register at class level. Figures are read from each manufacturer's current specification (not reproduced).*

### 3.3 Capability vs. protocol ceilings

Better hardware improves observation quality (Lesson 02 axes) - it does not change what the protocols expose. Authentication walls, presentation concealment, and integrity scopes are properties of the system observed (Modules 04-09). A wideband, high-resolution receiver still cannot recover concealed SUPI, forge AKA, or read protected content. Evaluations therefore state both: hardware capability *and* the protocol ceiling that bounds any research outcome.

## 4. Architecture and Internal Working

### 4.1 Receive-chain commonality

All receiver classes share the Lesson 01/Module 07 blocks (antenna → front-end → ADC → digital down-conversion → host software). Classes differ quantitatively (bandwidth, bits, reference) and in governance (TX presence), not conceptually. Evaluation therefore compares axes plus governance, never brand narratives.

### 4.2 Purpose-to-question matching

- Spectrum survey baseline → analyser or RX SDR with calibrated power reference.
- Broadcast structure learning → RX-only low-cost class.
- Offline reproducible analysis → any class + provenance discipline (Module 07 Lesson 02B).
- Laboratory AKA-conformance study → test USIM + development platform + shielding under institution policy (referenced, not taught operationally).
- Evidence handling → workstation with custody discipline (Module 11 register).

### 4.3 Governance matrix

RX-only instruments: ordinary. Measurement instruments (analysers): ordinary. TX-capable (HackRF, LimeSDR, bladeRF, USRP variants, signal generators): institutional authorisation + shielded-lab policy (Module 07 Lesson 03); this course provides no operational use. Test USIM: test-credentials governance. Shielding: laboratory safety policy.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph RX["Receive-only research instruments"]
        direction TB
        A1["RTL-SDR class"]
        A2["Antenna + analyser"]
        A3["Workstation (offline analysis)"]
    end
    subgraph LAB["Laboratory-governed classes"]
        direction TB
        B1["TX-capable SDR variants<br/>(HackRF, LimeSDR, bladeRF, USRP)"]
        B2["Signal generators"]
        B3["Shielding + test USIM + 5G dev platforms"]
    end
    NOTE["Course use: A classes for observation/analysis;<br/>B classes named for completeness only"]
    LAB ~~~ NOTE
```

*Figure 1 - Governance split of the thirteen families.*

```mermaid
flowchart TB
    Q["Research question"]
    HW["Hardware axes evaluated"]
    CEIL["Protocol ceiling (AKA/SUCI/integrity)"]
    OUT["Graded research outcome"]
    Q --> HW
    Q --> CEIL
    HW --> OUT
    CEIL --> OUT
```

*Figure 2 - Capability and ceiling jointly bound outcomes.*

## 6. Cellular Technologies Involved

All generations as observation subjects; the register's classes serve any band of interest per published frequency-range figures. Laboratory classes serve conformance study in authorised contexts only.

## 7. Protocols and Interfaces

Local interfaces only (host links, sample formats, workstation storage); no network interface operations. Protocol analysis remains Lessons 01–06 of Module 06 / property-level references.

## 8. Authentication and Security Mechanisms

Not applicable in the network sense; the evidence-layer analogue applies: device provenance (firmware hash at procurement), configuration summaries with saved samples, and custody for stored data (Module 11 Lesson 01). Test USIM use is governed by test-credential policy, never real subscriber data.

## 9. Attack Surface Analysis

- HW-1 Claim surface (marketing figures vs. specification).
- HW-2 Governance surface (TX-capable equipment policy).
- HW-3 Provenance surface (device/settings with samples).
- HW-4 Interpretation surface (class limits unnoticed).
- HW-5 Supply-chain surface (firmware/images).
- HW-6 Data-handling surface (saved samples, PIA duties).
Controls in §13.

## 10. Threat Model

- **Legitimate researcher:** selects least-capable sufficient class, documents provenance, honours governance.
- **Capability creep:** TX-capable hardware without authorised purpose - controlled by institutional register/policy (HW-2).
- **Analyst error:** claim/interpretation failure (HW-1/HW-4).
- **Data adversary:** custody/exposure of saved samples (HW-6, Module 11).
- **Supply chain:** firmware provenance (HW-5).
- **Assumptions under test:** published specification read; governance documented; provenance recorded; limits disclosed.

## 11. Documented Vulnerabilities and Research

- Established: SDR class trade-offs are documented in manufacturer specifications, and the passive-measurement research record applies them (Modules 07/09/15 classes).
- Standardised structure: band contexts referenced at role level from verified 3GPP specifications.
- Implementation-dependent: every class's real-world performance and each lab's governance.
- Negative: no hardware class changes protocol ceilings; no device "decrypts 5G" claim survives the Module 04-09 walls.

## 12. Offensive Security Research Perspective

The defensive framing is the whole of it: hardware understanding predicts what passive adversaries can observe (and therefore which privacy properties matter), and what laboratories can study safely (and therefore which mechanisms get evidence). The evaluation teaches choosing tools for questions - not using tools against systems. Any TX-capable path is outside this course and confined to institutional authorisation described at policy level (Module 07 Lesson 03).

## 13. Defensive Security Analysis

- HW-1: read specification figures; record both nominal and interface-limited spans.
- HW-2: equipment register, authorisation record, storage isolation, review.
- HW-3: provenance template per saved dataset.
- HW-4: limitation disclosure in every conclusion.
- HW-5: firmware hashes at procurement; update policy.
- HW-6: PIA retention/access for sample data.

## 14. Detection and Mitigation

Detecting evaluation errors: cross-check claims against specification; second-device checks; reviewer sampling of provenance. Mitigation: correct figures, downgrade claims, or discard non-evidence. No network detection is involved.

## 15. Research Exercise

1. Build the axes table for the thirteen families at class level with a specification citation family per row (figures not reproduced).
2. Least-capable selection: for three fictional defensive questions, select a class and justify; mark any question that would require a laboratory-governed class and why the course does not execute it.
3. Grade five claims: (a) "USRP is better because it can transmit"; (b) "RTL-SDR sufficient for narrowband saved-sample study at stated limits"; (c) "wideband label proves dynamic range"; (d) "test USIM with test subscription in shielded lab is the authorised study pattern"; (e) "better SDR breaks SUCI".
4. Draft the equipment-governance register header (six fields) for a fictional lab.

## 16. Example Scenarios

### Scenario A - Least-capable choice

A fictional broadcast-structure study selects RX-only low-cost class; records limits; saves provenance. **Lesson:** sufficiency is the criterion, not capability.

### Scenario B - Interface-limited claim

Advertised span vs. sustained throughput differ; the effective span is recorded. **Lesson:** multi-figure claims.

### Scenario C - Governance

A fictional lab holds a TX-capable unit; register entry, authorisation, and isolated storage are checked (policy-level). **Lesson:** HW-2 is administrative control.

### Scenario D - Ceiling discipline

"High-resolution capture of SA registration" yields SUCI forms only; the report states the SUCI ceiling explicitly. **Lesson:** hardware never outruns protocol design.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Capability class | RX-only vs. TX-capable grouping (governance marker) |
| Dynamic range | Weak-vs-strong signal observability |
| Front-end filtering | Preselection limiting aliasing |
| Instantaneous bandwidth | Span capturable at once |
| Reference clock | External frequency standard input |
| Shielding equipment | Enclosure/isolation hardware for authorised experiments |
| Test USIM | Laboratory credential for conformance study |

## 18. Technical Interview Questions

1. Which two figures decide a "wideband" claim?
2. Which hardware classes are RX-only research instruments in this register?
3. How is TX-capable equipment governed in this course?
4. Why does better hardware not change SUCI or AKA outcomes?
5. What is a reference clock for, and which class typically supports it?
6. What makes saved samples evidence-grade?
7. Which class would you choose for offline reproducible analysis, and why is the answer class-independent once samples are sound?

## 19. Knowledge Assessment

**Short answers:**

1. Name three evaluation axes.
2. Which family measures calibrated power?
3. Which family is a credential test artefact?
4. Which ceiling bounds every SDR outcome?

**Applied:**

5. Grade: (a) "HackRF spans more than RTL-SDR, therefore better for identity research"; (b) "analyser calibration check improves power claims"; (c) "shielded enclosure enables test-USIM study in authorised lab".
6. Write the six-field equipment register header for Scenario C.

**Answer-key outline:** (1) Any three from §3.1. (2) Spectrum analysers. (3) Test SIM/USIM. (4) Protocol ceilings (AKA/SUCI/integrity). (5) (a) Rejected: identity rows unchanged by hardware; compare RX axes only; (b) correct; (c) correct with laboratory policy. (6) ID; class; serial/provenance; authorisation reference; storage/isolation; review date.

## 20. Summary

The thirteen hardware families are evaluated by shared axes plus governance class: receive-only instruments for observation and offline analysis; laboratory-governed classes (TX-capable SDRs, generators, shielding, test USIM, development platforms) named for completeness under institutional policy; workstations under evidence discipline. Hardware capability is always bounded by protocol design. Lesson 02 applies the same method to the software family.

## 21. Research References

**Standards and technical specifications**

1. Device figures are manufacturer product documentation (read at source; not reproduced). Cellular context: verified 3GPP families in this project (e.g., TS 38.300 for NR structure at property level; TS 33.501 for security architecture) are referenced at role level only.

**Research context**

2. Passive-measurement research using these instrument classes is reviewed with full, verified citations in Modules 09 and 15. Module 07 Lessons 01-03 provide the SDR theory and boundary rules; Module 13 Lesson 02 evaluates the software family.

---

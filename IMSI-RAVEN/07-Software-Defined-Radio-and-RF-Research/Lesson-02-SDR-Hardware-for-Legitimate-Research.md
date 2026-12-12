# Lesson 02: SDR Hardware for Legitimate Research — RTL-SDR, USRP, HackRF, LimeSDR, bladeRF

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Evaluate SDR hardware by research-relevant axes: receive bandwidth, frequency range, duplex (RX-only vs. TX-capable), sample resolution, interface throughput, and clock/reference quality (properties, not settings).
2. Characterise the general classes represented by RTL-SDR, HackRF, LimeSDR, bladeRF, and USRP platforms for legitimate research purposes.
3. Distinguish receive-only research devices from transmit-capable devices, and explain why the distinction matters for the course's safety/legal boundary (Lesson 03).
4. Select an appropriate device class for stated passive-observation or offline-analysis research goals (documentation-only reasoning).
5. State limitations of low-cost classes (front-end filtering, dynamic range) and of high-performance classes (cost, complexity, calibration requirements) as research trade-offs.
6. Explain why device capability claims (e.g., "full duplex", "wideband") are properties to be graded against specification documents, not marketing labels.

## 2. Introduction

SDR hardware is the physical layer of the research instrument described in Lesson 01. For this course the question is not "how do I set up a radio" but "what class of radio is appropriate, capable, and lawful for a given research question". This lesson builds that evaluation framework across the five hardware families named in the course plan, using published capabilities at class level. It deliberately omits any operational detail: no drivers, tools configuration, antenna design, or transmit procedure.

## 3. Technical Background

### 3.1 Evaluation axes (property level)

- **Frequency range:** which bands the front-end can tune (cellular bands span low/mid/high ranges; each device covers a subset).
- **Receive bandwidth:** instantaneous span capturable (bounded by interface throughput).
- **Duplex/capability:** receive-only vs. transmit-capable (half-duplex or full-duplex at class level). Transmit capability is a *safety and legal boundary marker*, not a research feature taught here.
- **Sample resolution (bits):** dynamic range for weak-signal-near-strong analysis.
- **Interface throughput:** USB class vs. higher-throughput links bounding sustained bandwidth.
- **Clock/reference:** oscillator accuracy and external reference support as properties affecting frequency-error analysis.
- **Front-end filtering:** preselectors bounding aliasing (Lesson 01 RF-1).

### 3.2 Device classes (documented at class level)

- **RTL-SDR (receive-only, low-cost class):** originally DVB-T dongle repurposed; modest bandwidth and resolution; wide but front-end-limited coverage; strong value for passive observation of broadcast/beacon structure and learning. Limitations: limited dynamic range, no transmit, filtering-dependent aliasing.
- **HackRF One (half-duplex, transmit-capable class):** wide frequency range, moderate bandwidth, lower resolution; research community device. For this course: its transmit capability is irrelevant and excluded; its receive capability overlaps the RTL-SDR class with a different trade-off profile.
- **LimeSDR (transmit-capable, higher-throughput class):** wider bandwidth and better resolution than dongle classes, USB3-era throughput; used in research and testbed contexts. The course treats its receive properties only.
- **bladeRF (transmit-capable, wideband class):** comparable higher-bandwidth class with FPGA-included designs; receive properties only in this course.
- **USRP platform family (transmit-capable, laboratory-grade class):** modular daughterboard-based devices with high bandwidth, resolution, and reference-clock options; the class used in formal testbeds and academic labs (including the isolated-lab validation context of Modules 07/12). Receive properties only here.

*All transmit-capable devices are listed solely because the course plan names them; nothing in this course enables or instructs transmission. Any laboratory TX work belongs exclusively to authorised, shielded environments under Module 07 Lesson 03 and Module 12 rules.*

### 3.2b Grading device claims

Manufacturer specifications are primary sources for each device (they are product documentation, not 3GPP standards). A claim like "wideband" is graded against the stated instantaneous bandwidth figure and interface throughput, "sensitive" against noise-figure/dynamic-range figures, and "covers cellular" against the frequency-range chart. This course asserts only class-level statements above; exact figures must be read from each device's current specification.

## 4. Architecture and Internal Working

### 4.1 Common receive-chain blocks across classes

Antenna connector → RF front-end (band filters, LNA, tuner/mixer) → ADC(s) → digital interface (USB or higher-throughput link) → host software. Higher classes add better filtering, multiple channels, external reference inputs, and FPGA processing for decimation/streaming. The class differences are quantitative (bandwidth, resolution, reference quality) and qualitative (channel count, expandability) rather than conceptually different from Lesson 01's receive chain.

### 4.2 Matching device class to research goal (documentation-only)

| Research goal (defensive) | Appropriate class exemplars | Reasoning |
| --- | --- | --- |
| Learning spectrum/waterfall observation; broadcast structure | Low-cost RX-only class (RTL-SDR) | Sufficient bandwidth for narrowband structure; low cost; no TX |
| Wider-span passive observation; signal classification studies | Higher-bandwidth RX-capable classes (LimeSDR/bladeRF/USRP receive) | Wider instantaneous span; better dynamic range |
| Reproducible offline sample analysis | Any class + saved I/Q workflow (Lesson 02B) | Offline analysis is device-independent once samples are sound |
| Formal laboratory testbed work (authorised) | Laboratory-grade class (USRP family) | Reference clocks, bandwidth, modularity; used in isolated setups per Module 12 |
| Reference-cross-check of device claims | All | Manufacturer specification documents |

### 4.3 Limitations and trade-offs

- Low-cost classes: weaker filtering/dynamic range; limited bandwidth; interface-bound.
- Higher classes: cost, complexity, calibration/configuration knowledge burden (which this course does not teach operationally).
- All classes: no device enables attribution or identity recovery from protected signalling (Module 04 walls); hardware never transcends protocol protections.

## 5. Architecture Diagram

```mermaid
flowchart LR
    subgraph LOW["Low-cost RX-only class"]
        A1["Antenna"] --> F1["Front-end (limited filtering)"]
        F1 --> D1["ADC modest resolution"]
        D1 --> H1["Host software (offline/viewer)"]
    end
    subgraph HIGH["Laboratory-grade class"]
        A2["Antenna"] --> F2["Front-end (preselection, LNA)"]
        F2 --> D2["High-resolution ADC(s)"]
        D2 --> FPGA["FPGA processing"]
        FPGA --> H2["Host software / saved I/Q"]
        REF["External reference clock"] -.-> FPGA
    end
    LOW ~~~ HIGH
```

*Figure 1 — Class comparison (blocks only). Receive paths shown; transmit paths deliberately omitted.*

```mermaid
flowchart TB
    Q["Research question"]
    Q --> P{"Passive observation?"}
    P -->|"yes"| SEL["Select RX-capable class by<br/>bandwidth, dynamic range, reference"]
    P -->|"no: TX study (out of scope)"| OUT["Not part of this course;<br/>authorised shielded lab only (Module 07 Lesson 03)"]
    SEL --> PROV["Record provenance<br/>(device, band, time, settings summary)"]
```

*Figure 2 — Selection path with the excluded branch named exactly once.*

## 6. Cellular Technologies Involved

All generations are observation subjects; device frequency-range coverage against cellular bands is a property read from specification charts (no values asserted here). NR flexible numerology and LTE/Legacy bandwidths fall within the classes' ranges differently per device; the researcher matches published range figures to the band of interest.

## 7. Protocols and Interfaces

Local interfaces: USB classes vs. higher-throughput links (interface throughput as evaluation axis), sample-file interchange for offline work (Lesson 02B), and vendor/software APIs referenced by role only. No driver, library, or configuration guidance is provided; Module 13 evaluates software ecosystems theoretically.

## 8. Authentication and Security Mechanisms

Device-level security is limited to provenance and integrity of the research chain (who used which device, when, with what settings summary, producing which hashed sample files). There is no cryptographic peer authentication in passive observation. Supply-chain trust (device firmware provenance) is an assurance item for laboratory procurement, not a subject expanded here.

## 9. Attack Surface Analysis

1. **HW-1 Interpretation surface:** class figures misread (bandwidth vs. range vs. resolution).
2. **HW-2 Provenance surface:** device/settings not recorded with samples.
3. **HW-3 Aliasing/filtering surface:** front-end limits unnoticed (Lesson 01 RF-1).
4. **HW-4 Capability-creep surface:** TX-capable hardware present in a research programme without an authorised purpose and controls (Lesson 03 governs).
5. **HW-5 Supply-chain surface:** firmware/device provenance.

## 10. Threat Model

- **Legitimate researcher (primary actor):** needs reproducible, lawful, well-documented observation; hardware choice serves evidence quality and legal clarity.
- **Negligent/unauthorised actor:** could misuse TX-capable hardware; the course's boundary (Lesson 03) and institutional authorisation (Module 12) are the controls. No capability is described here that would assist misuse.
- **Data adversary:** tampering with sample files/provenance; controls are hashing, custody, and documented settings summaries (Module 11).
- **Assumptions under test:** device suitability documented, provenance recorded, legal boundaries acknowledged, limits disclosed.

## 11. Documented Vulnerabilities and Research

- **Established:** device classes and their trade-offs are documented in manufacturer specifications and open research usage (Module 13 evaluates tool ecosystems theoretically; Module 15's passive-measurement case studies cite specific deployments of such instruments).
- **Demonstrated limits:** hardware cannot recover protected identity (Module 04); spectrum observation cannot attribute legitimacy (Module 05).
- **Implementation-dependent:** front-end quality, calibration, driver/software quality per ecosystem.
- **Negative:** no device class changes the protocol-level ceilings this course has established.

## 12. Offensive Security Research Perspective

Defensive framing: understanding hardware classes lets a defender predict what passive adversaries can observe (coverage/bandwidth/dynamic range) and therefore which privacy properties matter (concealment, lifecycle, minimisation). The course does not teach using any device against a network; any transmit-capable path is out of scope and confined to authorised laboratory settings described at policy level only (Lesson 03, Module 12).

## 13. Defensive Security Analysis

- Choose the minimum capable class for the research question (reduce capability creep).
- Record provenance per sample (HW-2 control).
- Cross-check class figures against current specifications (HW-1).
- Disclose observation limits (HW-3).
- Keep TX-capable equipment governed by institutional policy (HW-4).

## 14. Detection and Mitigation

Analysis-error detection: second-device cross-checks, numeric summaries beside waterfalls, retained raw samples, documented settings summaries. For organisational programmes: equipment registers, authorisation records, custody of saved data (Module 11). No network-side detection content belongs here (that is Module 10's subject).

## 15. Research Exercise

1. Build the evaluation-axes table (axis | why it matters | artefact where documented) for the five device classes at published-spec level.
2. For three fictional research goals, select the minimum capable class and justify (documentation-only).
3. Classify five statements by HW surface: "wideband advertised, interface-limited in practice"; "saved samples lack device settings"; "offline replay reproduces classification"; "TX-capable device stored with no authorised purpose"; "firmware hash recorded at procurement".
4. Write a 5-line equipment-governance policy summary for a fictional lab (register, authorisation, custody, TX isolation, review).

## 16. Example Scenarios

Fictional laboratory context; no real device configuration.

### Scenario A — Minimum-capable selection

A fictional study of narrowband beacon structure selects the RX-only low-cost class; a wider-span classification study selects a higher-bandwidth RX-capable class. Both record provenance. **Lesson:** match class to question (HW-1).

### Scenario B — Interface-limited claim

A fictional device advertises wide bandwidth but its USB-class interface sustains less; the analyst grades the claim against both figures and records the effective span. **Lesson:** claims are multi-figure properties.

### Scenario C — Capability creep

A fictional programme holds a TX-capable unit without an authorised purpose; the governance finding is filed (register/isolation), and the research continues on RX-capable classes. **Lesson:** HW-4 with policy owner.

### Scenario D — Reference clock matters

A fictional frequency-offset analysis benefits from external reference support on the laboratory-grade class; the low-cost class's oscillator error is documented as a limit instead. **Lesson:** disclose class limits rather than over-interpret.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Dynamic range | Ability to observe weak signals near strong ones |
| Duplex | Receive-only vs. half/full-duplex transmit capability (boundary marker) |
| Front-end filtering | Preselection limiting aliasing |
| Instantaneous bandwidth | Span capturable at one time |
| Reference clock | External frequency standard improving accuracy |
| RX-only class | Devices without transmit capability |
| Sample resolution | ADC bits bounding dynamic range |
| Throughput | Interface limit on sustained sample rate |

## 18. Technical Interview Questions

1. Evaluate "wideband" as a claim: which two figures decide it?
2. Why does the course name TX-capable classes at all, and what does it never do with them?
3. Which class suits reproducible offline analysis, and why is the answer device-independent at that stage?
4. What provenance fields accompany a saved sample file?
5. How do front-end filtering limits interact with Lesson 01's aliasing surface?
6. Which hardware property most affects weak-signal analysis in dense spectrum, and why?
7. What is the minimum-capable-class principle, and which surface does it control?

## 19. Knowledge Assessment

**Short answers:**

1. Which device class is receive-only in this lesson's exemplars?
2. Which class exemplifies laboratory-grade modular equipment?
3. Name two evaluation axes besides frequency range.
4. What governs TX-capable equipment in the course?

**Applied:**

5. Grade: (a) "USRP is better because it transmits"; (b) "RTL-SDR sufficient for saved narrowband observation at stated limits"; (c) "device marketing label proves dynamic range".
6. Write the provenance line for a fictional saved sample (device class, band, time, settings summary, hash).

**Answer-key outline:** (1) RTL-SDR. (2) USRP family. (3) Any two of: bandwidth; resolution; throughput; reference; filtering. (4) Institutional authorisation and shielded-lab policy only (Lesson 03). (5) (a) Rejected: TX irrelevant; grade by RX properties; (b) accepted with disclosure; (c) rejected: specification figures required. (6) Example: "Laboratory-grade-class RX, fictional band, YYYY-MM-DDThh:mmZ, settings summary v0, sha256: (fictional hex)".

## 20. Summary

SDR hardware for legitimate research is evaluated by receive properties and evidence discipline: bandwidth, range, resolution, throughput, filtering, reference quality, and provenance. The five named families span receive-only low-cost to laboratory-grade classes; transmit capability exists in some but is outside this course entirely. Device claims are graded against published specifications; saved samples are graded by provenance and disclosed limits. Lesson 02B now teaches the offline analysis workflow these devices feed.

## 21. Research References

**Standards and technical specifications**

1. Device capability figures are product documentation from each manufacturer (not reproduced here; consult current specifications at source). Cellular band context: 3GPP specifications already verified in this project (e.g., TS 38.300 for NR structure at property level) and ITU/regulatory band allocations referenced at role level only.

**Research context**

2. Passive cellular measurement studies and SDR-based research methodology are reviewed with full, verified citations in Modules 09 and 15; open-source tool ecosystems are evaluated theoretically in Module 13. Exact bibliographic details are consolidated in `REFERENCES.md` when completed.

---

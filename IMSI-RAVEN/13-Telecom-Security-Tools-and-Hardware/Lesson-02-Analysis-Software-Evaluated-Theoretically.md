# Lesson 02: Analysis Software Evaluated Theoretically (GNU Radio, Wireshark, URH, Inspectrum, Gqrx, SDR++)

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Evaluate six software ecosystems by research role: signal-processing framework (GNU Radio), protocol dissection (Wireshark), modulation/bit-level analysis (Universal Radio Hacker), spectrum inspection (Inspectrum), and receiver GUI (Gqrx, SDR++).
2. State each tool's purpose, relevant data types, legitimate research applications, limitations, and safe-use boundary at documentation level.
3. Distinguish analysis software (offline/saved data) from receiver control (live device) and from any transmit function (excluded).
4. Explain the evidence discipline for software-based analysis: versioned processing descriptions, saved raw samples, reproducible method metadata.
5. Select a software class for a defensive question and justify with least-capable-sufficiency and reproducibility.
6. Grade tool capability claims ("decodes IMSI", "cracks encryption") against protocol ceilings and documented function.

## 2. Introduction

The software family completes the research instrument: hardware captures, software interprets. Six ecosystems cover standard practice - flowgraph processing, packet/SDR protocol dissection, bit-level modulation analysis, spectral inspection, and receiver GUIs - each with a specific role, each governed by the same rule: analysis operates on authorised/synthetic data, describes method reproducibly, and claims nothing beyond what the data supports. This lesson is an evaluation register, not a tutorial.

## 3. Technical Background

### 3.1 Tool register (documentation level)

| Tool | Class | Purpose | Relevant data | Limitations | Safe-use boundary |
| --- | --- | --- | --- | --- | --- |
| GNU Radio | Signal-processing framework | Flowgraph-based DSP: filters, demodulators, analysis blocks with GUI concepts | Saved I/Q; synthetic streams | Steep learning curve; block-level correctness matters; real-time performance hardware-bound | Offline/synthetic processing; no transmit flowgraphs taught |
| Wireshark | Protocol dissector / capture viewer | Reads pcap classes including encapsulated cellular signalling where dissectors exist (e.g., S1AP/NGAP/Diameter over documented encapsulations) | Authorised capture files; synthetic pcaps | Dissector coverage varies by release; cannot decrypt protected content; interpretation requires protocol knowledge | Authorised/synthetic captures only |
| Universal Radio Hacker (URH) | Bit/modulation analysis | Modulation identification, bit inspection, protocol reverse-engineering aids on saved samples | Saved I/Q of authorised/synthetic signals | Heuristic; misclassification risk; not a cellular decoder | Offline samples only; the course teaches no signal generation |
| Inspectrum | Spectral inspection | Visual analysis of raw I/Q: amplitude/frequency/time features, burst selection | Saved I/Q | Visual, not automated; subjective without method records | Offline viewer use |
| Gqrx | Receiver GUI | Live receive tuning, spectrum/waterfall, basic demodulation via supported SDRs | Live device stream | Receive GUI only; no protocol interpretation; device-dependent | Passive observation with hardware governance (Lesson 01) |
| SDR++ | Receiver GUI | Live receive spectrum/waterfall and demodulation with broader SDR support | Live device stream | As Gqrx; feature variance per release | As Gqrx |

*Table 1 - Software register. Descriptions are documentation-level; no configuration or command detail is given or implied.*

### 3.2 Data types and evidence

Two data classes recur: saved complex-baseband sample files (I/Q) and packet/protocol captures (pcap-class). Evidence discipline: preserve raw data, hash it, record the processing description (tool + version + parameter intent as method metadata), and ensure the description is sufficient for another analyst to reproduce the result - Module 07 Lesson 02B and Module 11 Lesson 01 applied to software.

### 3.3 What these tools can and cannot establish

Can: visualise spectrum, classify modulation families, dissect unprotected signalling classes from authorised captures, and make processing reproducible.

Cannot: recover concealed SUPI, decrypt protected content, prove a cell's legitimacy, or substitute for records correlation. Claims that a tool "finds IMSI catchers" or "decrypts 5G" are graded against Modules 04-10 ceilings and returned.

## 4. Architecture and Internal Working

### 4.1 Analysis pipeline

Capture (hardware, authorised) → preserve raw + hash → processing description (tool/version/method) → analysis (spectral, bit-level, dissector) → findings typed by register (Module 10 case records) → report with limits. Each stage has an artefact.

### 4.2 Tool-class matching

| Defensive question | Least sufficient class | Why |
| --- | --- | --- |
| What occupies this band? | Receiver GUI (live RX) | Immediate spectrum view; no interpretation claims |
| Where are bursts in this saved file? | Inspectrum | Burst selection on saved I/Q |
| What modulation family is this? | URH (heuristic, labelled) | Bit/modulation aids with stated uncertainty |
| What does this authorised S1AP/NGAP capture contain? | Wireshark (dissectors) | Protocol-level view of unprotected classes |
| Can I build a reproducible processing chain? | GNU Radio | Flowgraph method description |
| Can I attribute a false cell? | None of these alone | Requires records correlation (Modules 03/10) |

### 4.3 Reproducibility rules

Version every tool; record parameter intent; keep raw input hashed; keep outputs regenerable; state heuristic uncertainty where tools classify.

### 4.4 Open-source evaluation criteria (documentation level)

Maturity/activity, documentation quality, data-format interoperability, determinism of processing, and security posture of the tool itself (parsing untrusted input is a host-security question - Module 07 Lesson 03 awareness). These are the criteria an assessor applies without operational detail.

## 5. Architecture Diagram

```mermaid
flowchart LR
    HW["Authorised capture"] --> RAW["Raw data + hash"]
    RAW --> PROC["Processing description<br/>(tool, version, method)"]
    PROC --> GUI["Receiver GUI<br/>(live RX: Gqrx/SDR++)"]
    PROC --> INS["Inspectrum<br/>(spectral/burst)"]
    PROC --> URH["URH<br/>(bit/modulation, heuristic)"]
    PROC --> WS["Wireshark<br/>(protocol dissection)"]
    PROC --> GR["GNU Radio<br/>(flowgraph DSP)"]
    GUI --> FIND["Typed findings + limits"]
    INS --> FIND
    URH --> FIND
    WS --> FIND
    GR --> FIND
```

*Figure 1 - Tool roles in one reproducible pipeline.*

```mermaid
flowchart TB
    subgraph CLAIM["Capability claims"]
        direction TB
        C1["Visualise spectrum"]
        C2["Classify modulation (heuristic)"]
        C3["Dissect unprotected classes"]
        C4["Reproduce processing"]
    end
    subgraph NEG["Ceilinged"]
        direction TB
        N1["Recover SUPI"]
        N2["Decrypt protected content"]
        N3["Prove cell legitimacy"]
        N4["Detect catchers alone"]
    end
    CLAIM ~~~ NEG
```

*Figure 2 - What the software family can and cannot establish (§3.3).*

## 6. Cellular Technologies Involved

Data sources span all generations via authorised captures (NAS/RRC/S1AP/NGAP/Diameter dissectors), saved samples of any band, and synthetic training sets. No live-network interaction is part of this lesson beyond governed passive RX where hardware policy allows (Lesson 01).

## 7. Protocols and Interfaces

Local interfaces: sample and pcap file formats, host device interfaces for RX GUIs, storage/evidence paths. No network protocol is operated or configured; protocol content is analysed only where an authorised capture exists (Module 06 property-level treatment).

## 8. Authentication and Security Mechanisms

No network authentication is involved. Evidence-layer properties apply: provenance (tool/version/method), integrity (hashes), custody (Module 11). Tool-supply-chain trust (where software comes from, signed releases, dependency exposure) is an organisational assurance item for laboratories; the parse-untrusted-input caution from Module 07 Lesson 03 applies to binary sample files as to any data.

## 9. Attack Surface Analysis

- SW-1 Processing-description surface (irreproducibility).
- SW-2 Heuristic-classification surface (URH overconfidence).
- SW-3 Dissector-coverage surface (Wireshark release variance).
- SW-4 GUI-impression surface (waterfall aesthetics over numeric method).
- SW-5 Tool-supply-chain surface (provenance/updates).
- SW-6 Host-parsing surface (untrusted sample handling).
Controls in §13.

## 10. Threat Model

- **Researcher:** selects least-sufficient class, records method, respects data governance.
- **Error adversary:** the SW register (irreproducibility, heuristic overreach, release-variance citations, impression-driven claims).
- **Host adversary:** untrusted sample files as parser input (host hygiene).
- **Supply-chain concern:** tool provenance/updates (organisational).
- **Assumptions under test:** versions recorded; raw data hashed; heuristics labelled; claims ceiling-checked.

## 11. Documented Vulnerabilities and Research

- Established: tool roles are documented in each project's own documentation (open-source ecosystems), and the course evaluates them at that level.
- Standardised structure: dissected protocol families are the verified TS families.
- Implementation-dependent: every version's behaviour and every analysis.
- Negative: no tool in the register provides identity recovery or legitimacy proof; claims otherwise are returned per §3.3.

## 12. Offensive Security Research Perspective

The defensive skill is choosing and documenting the minimal chain: GUI to find, Inspectrum to select, URH to classify (with uncertainty), Wireshark to dissect authorised captures, GNU Radio to make the chain reproducible. The "adversarial" part is reviewing your own chain for unreproducible steps and unlabelled heuristics - and refusing to claim anything the chain cannot establish.

## 13. Defensive Security Analysis

- SW-1: versioned processing description per result.
- SW-2: heuristic labels + second method where classification matters.
- SW-3: release-pinned citations.
- SW-4: numeric summaries alongside visuals.
- SW-5: procurement/update policy; signed sources where available.
- SW-6: host hygiene for untrusted inputs.
- All: raw-data preservation with hash; PIA-governed retention.

## 14. Detection and Mitigation

Detect analysis errors by replay (second analyst regenerates outputs from raw + description), cross-tool checks, and review against ceilings. Mitigate by correcting the description, downgrading the claim, or returning. No network detection is involved.

## 15. Research Exercise

1. Complete Table 1 entries for two tools with a specification/documentation citation family each (no figures).
2. For three fictional defensive questions, select minimal tool chains and justify; mark any question no tool can answer alone.
3. Grade five claims: (a) "Wireshark decodes 5G NAS, so it can read protected messages"; (b) "URH identified the modulation, so it is certain"; (c) "GNU Radio flowgraph description makes the analysis reproducible"; (d) "Inspectrum proves a burst is a false base station"; (e) "Gqrx is sufficient for spectrum survey at its limits".
4. Draft the processing-description header (fields only) for a fictional saved-sample analysis.

## 16. Example Scenarios

### Scenario A - Reproducible chain accepted

Fictional file hash + Inspectrum burst selection + URH classification labelled heuristic + documented limits. Accepted as method-grade observation with no attribution.

### Scenario B - Dissector overclaim returned

"Wireshark showed the decoded NAS, therefore the subscriber was identified": returned; dissectors display unprotected classes and protected messages remain opaque (Module 04 ceilings).

### Scenario C - Heuristic overconfidence

URH modulation guess unsupported by second method: downgraded to hypothesis.

### Scenario D - GUI impression corrected

Waterfall impression of "constant" activity corrected by numeric summary (duty-cycle table), which becomes the reported method.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Dissector | Protocol parser/display component (Wireshark) |
| Flowgraph | Block-network processing description (GNU Radio) |
| Heuristic classification | Tool-assisted inference requiring uncertainty labels |
| pcap-class | Packet capture file family |
| Processing description | Versioned method metadata enabling replay |
| Saved I/Q | Complex-baseband sample file for offline analysis |

## 18. Technical Interview Questions

1. Match each tool to its research role in one line.
2. Why is a GUI observation not a method?
3. What does a dissector show that is protocol-level, and what can it never show?
4. Which tool would you use to describe a processing chain reproducibly?
5. What uncertainty must accompany heuristic classification?
6. How do saved samples become evidence?
7. Which application class is excluded entirely, and how?

## 19. Knowledge Assessment

**Short answers:**

1. Which tool dissects protocol captures?
2. Which tool is a live RX GUI?
3. Which class does a flowgraph framework belong to?
4. What must accompany every saved dataset?

**Applied:**

5. Classify: (a) burst selection on saved I/Q; (b) NGAP dissection of an authorised capture; (c) modulation heuristic; (d) live band survey.
6. Write the two-sentence evidence statement for a fictional URH result.

**Answer-key outline:** (1) Wireshark. (2) Gqrx/SDR++. (3) DSP framework (GNU Radio). (4) Hash + processing description. (5) (a) Inspectrum; (b) Wireshark; (c) URH; (d) Gqrx/SDR++. (6) "URH classified the bursts as candidate X (heuristic). This classification is unconfirmed pending a second method; no identity or attribution conclusion is drawn."

## 20. Summary

The six software ecosystems are evaluated by role and boundary: live RX views (Gqrx, SDR++), spectral inspection (Inspectrum), bit/modulation aids (URH), protocol dissection (Wireshark), and reproducible DSP chains (GNU Radio) - all receive-only/offline, all evidence-disciplined, none able to exceed protocol ceilings. Together with Lesson 01's hardware register this completes the instrument. Lesson 03 evaluates the simulated core/RAN platforms (Open5GS, free5GC, UERANSIM, srsRAN) as laboratory software subjects.

## 21. Research References

**Standards and technical specifications**

1. Tool capabilities are documented by each project's own documentation (open-source ecosystems; not reproduced here). Dissected protocol families: verified 3GPP TS families in this project (e.g., TS 24.501, TS 38.413, TS 29.272).

**Research context**

2. Offline analysis methodology follows Module 07 Lesson 02B and Module 11 Lesson 01; measurement literature using these tools is reviewed with full, verified citations in Modules 09 and 15.

---

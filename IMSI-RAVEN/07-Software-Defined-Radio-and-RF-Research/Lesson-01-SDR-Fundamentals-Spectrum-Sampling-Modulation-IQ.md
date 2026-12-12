# Lesson 01: SDR Fundamentals — Spectrum, Sampling, Modulation, I/Q

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Define spectrum, frequency, bandwidth, and the relationship between time-domain and frequency-domain representations.
2. Explain sampling at concept level (Nyquist criterion, aliasing, baseband vs. passband representation) without deriving hardware-specific configurations.
3. Explain modulation as information mapped onto carrier properties (amplitude, frequency, phase) and classify common families (ASK/FSK/PSK/QAM/OFDM) by concept.
4. Explain I/Q representation: why complex baseband samples capture both amplitude and phase, and what a constellation diagram shows.
5. Relate these concepts to cellular observations: what a receive-only observer can and cannot conclude from spectrum/samples at an abstract level.
6. State the research-safety boundaries for RF work in this course (receive-only, offline, authorised laboratory).

## 2. Introduction

Software-defined radio (SDR) replaces fixed analog processing with general-purpose digital processing: samples captured by a radio front-end are analysed by software. For cellular security research this is a foundational capability: it enables passive observation, offline analysis, and controlled laboratory experimentation. This lesson builds the vocabulary (spectrum, sampling, modulation, I/Q) needed for the rest of the module, at conceptual precision and without operational detail.

## 3. Technical Background

### 3.1 Spectrum and signals

A radio signal is an electromagnetic waveform varying in time. Its **frequency-domain** description (spectrum) decomposes that variation into component frequencies: **carrier frequency** (centre of interest), **bandwidth** (extent of occupied frequencies), and properties like spectral power distribution. Cellular channels occupy defined bandwidths within licensed bands; observers select a centre frequency and capture a span at or below the hardware's capability.

Two representations are equivalent descriptions of the same signal: time-domain (waveform amplitude/phase over time) and frequency-domain (amplitude/phase per frequency component). The Fourier relationship between them is the mathematical foundation: analysis tools present either view of the same captured data.

### 3.2 Sampling and digitisation

An analog signal is converted to discrete samples at a sampling rate. The **Nyquist–Shannon sampling theorem** states that a band-limited signal can be reconstructed from samples taken at more than twice its bandwidth. Consequences taught conceptually:

- **Aliasing:** energy outside the intended band folds into the captured band if the front-end filter does not reject it. Real SDR front-ends have finite filters; aliasing is an observation-quality issue, not merely theory.
- **Baseband vs. passband:** a radio signal at a carrier is shifted down to complex baseband for sampling and analysis; the captured span is centred near zero after shifting.
- **Quantisation:** sample bit depth bounds dynamic range (weak signals near strong ones); gain settings trade sensitivity against clipping.

No sample-rate values, gains, or capture configurations are given in this course; those are hardware/laboratory specifics outside our teaching scope.

### 3.3 Modulation families (concept level)

Modulation maps information onto carrier properties:

- **Amplitude-shift keying (ASK):** amplitude states.
- **Frequency-shift keying (FSK):** frequency deviations (GSM's GMSK is a continuous-phase-derived family at concept level).
- **Phase-shift keying (PSK):** phase states.
- **Quadrature amplitude modulation (QAM):** combined amplitude/phase constellations (LTE/NR use OFDMA with adaptive modulation classes).
- **OFDM/OFDMA:** many closely spaced subcarriers carrying modulated symbols, with cyclic structure making equalisation tractable.

Cellular systems select modulation per channel/conditions; an observer's task is generally classification and analysis at structure level, not demodulator engineering. This course does not teach demodulation implementations or transmission.

### 3.4 I/Q representation and constellations

Any band-limited real signal can be represented as two components: **in-phase (I)** and **quadrature (Q)** at 90 degrees phase offset. Complex samples s = I + jQ capture amplitude (magnitude) and phase (angle) simultaneously. A **constellation diagram** plots symbol samples in the I/Q plane; symbol clusters reveal modulation order and noise quality at a glance. I/Q is the standard interchange format for SDR data, which is why offline sample files (Module 07 Lesson 02B) are analysed in this representation.

## 4. Architecture and Internal Working

### 4.1 Receive chain (block level)

Antenna → RF front-end (filtering, amplification, optional down-conversion) → tuner/analog-to-digital conversion (sampling at the configured rate) → digital down-conversion and decimation in the SDR or host → complex baseband sample stream delivered to software (viewer, flowgraph, offline file). This chain is the research instrument for passive observation; the lesson names blocks only.

### 4.2 Signal-processing concepts downstream

- **Filtering:** band selection and pulse shaping concepts.
- **Synchronisation:** timing and carrier recovery as *concepts* an analysis tool performs; their failure produces smeared constellations.
- **Demodulation and decoding:** mapping symbols back to bits and applying protocol-layer parsing (Module 06 property-level treatment).
- **Spectrogram:** time-frequency power display; the standard "what happened when" view for observation work.

### 4.3 Observation quality factors (conceptual)

Dynamic range (strong neighbours vs. weak target), aliasing rejection, clock accuracy/stability (frequency error), and noise figure jointly bound what can be concluded. The professional habit is to state these limits with any observation, not to over-interpret a waterfall display.

### 4.4 What receive-only observation can and cannot establish

- Can: presence of energy in a band, protocol-structure classification at research level, timing/pattern description, offline reproducibility from saved samples.
- Cannot: attribution of an emitter's identity/authority (Module 05 taxonomy requires off-air evidence), subscriber-identity content (protected signalling), or any claim about intent or legitimacy from spectrum appearance alone.

## 5. Architecture Diagram

```mermaid
flowchart LR
    AN["Antenna"] --> FE["RF front-end<br/>filter, amp, tune"]
    FE --> ADC["ADC<br/>sampling"]
    ADC --> DDC["Digital down-conversion<br/>+ decimation"]
    DDC --> IQ["Complex baseband<br/>I/Q samples"]
    IQ --> VIEW["Spectrum / waterfall viewer"]
    IQ --> FILE["Offline sample file"]
    IQ --> FLOW["Flowgraph processing<br/>filter, sync, demod concepts"]
```

*Figure 1 — Receive chain (blocks only; no values).*

```mermaid
flowchart TB
    subgraph DOMAINS["Two equivalent views"]
        direction LR
        TD["Time domain<br/>waveform / samples"]
        FD["Frequency domain<br/>spectrum / bandwidth"]
        TD <-->|"Fourier relationship"| FD
    end
    subgraph IQP["I/Q plane"]
        direction LR
        I["In-phase axis"]
        Q["Quadrature axis"]
        CONST["Constellation view<br/>(symbol clusters)"]
        I --- CONST
        Q --- CONST
    end
    DOMAINS --- IQP
```

*Figure 2 — Representations of one signal: time, frequency, and the I/Q plane.*

## 6. Cellular Technologies Involved

- **GSM:** GMSK-class modulation concept; narrowband channels; burst structure visible as time patterns.
- **UMTS:** W-CDMA spread-spectrum concept; wider occupied bandwidth.
- **LTE/NR:** OFDMA with subcarrier grids and adaptive modulation; the NR flexible-numerology concept (multiple subcarrier spacings) at architecture level.

All are observation subjects in receive-only research; none is transmitted in this course.

## 7. Protocols and Interfaces

The samples themselves are not protocol messages; protocol structure appears only after demodulation/decoding (Module 06 treatment). The relevant interfaces here are local data formats (sample-file interchange, standard viewer inputs) referenced by role, not by format specification. No capture or decoding procedures are provided.

## 8. Authentication and Security Mechanisms

Not applicable in the cryptographic sense: RF observation has no peer authentication. The security-relevant properties are *evidence* properties: provenance (which antenna, band, time, device configuration), integrity of saved samples, and reproducibility. An observation without provenance is not evidence (Module 11 chain-of-custody applies to sample files as to any artefact). This row is included deliberately so the lesson matches the course's structure honestly rather than inventing crypto where none exists.

## 9. Attack Surface Analysis

Research-observation surfaces (defensive reading):

1. **RF-1 Observation-quality surface:** aliasing, dynamic range, clock error limiting conclusions.
2. **RF-2 Classification surface:** modulation/protocol inference errors.
3. **RF-3 Attribution surface:** over-claiming identity/legitimacy from spectrum (Module 05 taxonomy).
4. **RF-4 Evidence surface:** provenance/integrity of sample files.
5. **RF-5 Safety/legal surface:** receive-only/offline/authorised boundaries (Module 07 Lesson 03).

## 10. Threat Model

- **Adversary A (passive observer)** is the *user* of this instrument, not its victim: the SDR researcher is doing what any observer can do. The threat model of this lesson concerns what such observation may *not* be used for (unlawful interception of content is outside receive-only research on protected signalling; Module 11 legal boundaries).
- **Adversary B/C/D/E** are not enabled by SDR fundamentals; samples of protected signalling do not yield identities or keys (Module 04 walls).
- **Evidence adversary:** intentional or accidental misattribution (RF-2/RF-3) and provenance loss (RF-4) are the failure modes a research programme controls.
- **Assumptions under test:** observation legality/authorisation (Lesson 03), sample provenance, quality-limit disclosure, attribution restraint.

## 11. Documented Vulnerabilities and Research

- **Standardised/established concepts:** sampling theory, I/Q baseband representation, modulation families, and spectrum/time equivalence are textbook engineering (no 3GPP-specific citation needed; SDR ecosystems such as GNU Radio document them in tool documentation, Module 13).
- **Research record:** passive cellular measurement studies (e.g., paging/identity emission measurements) rely on exactly these receive-only capabilities; their findings are reviewed in Module 09/15 under their own grades.
- **Demonstrated limits:** spectrum appearance does not attribute legitimacy (Module 05 Lesson 01); protected signalling does not yield subscriber identity to observers.
- **Implementation-dependent:** front-end quality, aliasing, clock error, and analyst inference errors.

## 12. Offensive Security Research Perspective

This course's stance is defensive: the "offensive" value of SDR fundamentals is *understanding what an observer can and cannot learn*, which informs both threat models (what passive adversaries may glean) and defences (concealment, lifecycle, protection). No transmission, jamming, or interception technique is taught or exercised. Legitimate laboratory use is receive-only or isolated, as Lesson 03 and Module 12 define.

## 13. Defensive Security Analysis

- State observation limits (bandwidth, dynamic range, clock error) with every artefact.
- Preserve provenance: device settings summary, antenna/band, timestamp source, sample-file hash.
- Keep classification claims at structure level; route identity/legitimacy claims to Module 05's off-air evidence standard.
- Use offline analysis (Lesson 02B) for reproducibility; prefer saved I/Q plus documented processing over live-only impressions.

## 14. Detection and Mitigation

For the researcher's own programme, "detection" means detecting analysis errors: cross-check classification with a second method; retain raw samples for re-analysis; compare waterfall impressions against numeric summaries; record confounders (nearby strong emitters, known interference). For network defenders, SDR observation is part of Module 10's research toolkit; it does not itself detect anything without the corroboration framework taught there.

## 15. Research Exercise

1. Explain in one paragraph each: why every real band-limited signal has an I/Q representation; what aliasing is and how it corrupts conclusions; what a constellation cluster's spread indicates.
2. Given a synthetic description (fictional): a saved sample file with stated band span and a waterfall showing bursty energy, write the strongest defensible observation sentence and two sentences you must NOT write (attribution/intent).
3. Classify three statements by RF surface: "the bursts repeat every X pattern" (RF-1/2), "this is a rogue base station" (RF-3), "the samples were saved without device settings" (RF-4).
4. Draft a three-line provenance record template for a fictional observation (who/where/band/time/device settings summary/hash).

## 16. Example Scenarios

Fictional environment: **Operator Fictional-01** cells in a fictional city; all values illustrative only.

### Scenario A — Correct passive description

An observer records a saved I/Q file of a fictional band span. Waterfall shows periodic bursty structure. Correct statement: "periodic bursty energy was observed in the stated band during the stated window; structure is consistent with a slotted radio interface at classification level; no identity or legitimacy conclusion is drawn." **Lesson:** describe, classify, stop.

### Scenario B — Aliasing-induced error

A strong out-of-band fictional emitter folds into the captured span; the analyst initially attributes the energy to an in-band source. After noting front-end filter limits, the conclusion is corrected to "aliased energy, source out-of-band, classification withdrawn". **Lesson:** RF-1 discipline saves conclusions.

### Scenario C — Attribution overreach

A draft says "the strong signal proves an unauthorised tower". Correction: spectrum strength has many benign causes (new site, optimisation, indoor system); legitimacy requires Module 05 off-air evidence (plan/records). **Lesson:** RF-3.

### Scenario D — Provenance failure

A sample file lacks device settings and timestamp source; a later review cannot reconstruct what was observed. The file is archived as non-evidence and the observation repeated under the provenance template. **Lesson:** RF-4 (Module 11 custody applies).

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Aliasing | Out-of-band energy folding into the sampled band |
| Bandwidth | Extent of occupied frequencies |
| Baseband | Signal shifted to zero centre for sampling/analysis |
| Constellation | I/Q-plane plot of symbol samples |
| I/Q | In-phase/quadrature components; complex baseband representation |
| Nyquist criterion | Sampling at more than twice the band-limit for reconstruction |
| OFDM(A) | Multi-subcarrier modulation (access) family |
| Quantisation | Amplitude discretisation; bounds dynamic range |
| Sample file | Stored complex baseband data (offline analysis artefact) |
| Spectrogram / waterfall | Time-frequency power display |

## 18. Technical Interview Questions

1. Explain why I/Q carries amplitude and phase in one sample stream.
2. What is aliasing, what causes it in real front-ends, and how does an analyst detect its effects?
3. Distinguish time-domain and frequency-domain descriptions and their interchange.
4. Classify ASK/FSK/PSK/QAM/OFDM by carrier property.
5. What does a constellation cluster's spread tell you, and what does it not tell you?
6. Which observation-quality factors must accompany any saved-sample conclusion?
7. Why can receive-only observation never establish base-station legitimacy?

## 19. Knowledge Assessment

**Short answers:**

1. State the Nyquist criterion conceptually.
2. Name the two axes of the I/Q plane.
3. What does a spectrogram display?
4. Which course rule applies to sample files as evidence?

**Applied:**

5. Grade: (a) "burst period observed in saved samples"; (b) "tower attributed from signal strength"; (c) "offline replay of saved samples reproduces the waterfall".
6. Write the 60-word provenance record for a fictional observation (Scenario D corrected).

**Answer-key outline:** (1) Sample more than twice the bandwidth. (2) In-phase; quadrature. (3) Time-frequency power. (4) Provenance/custody (Module 11). (5) (a) standardised method level, valid observation; (b) rejected RF-3 overreach; (c) reproducibility property supported. (6) Observer, place, band/time, settings summary, hash, limitation note.

## 20. Summary

SDR fundamentals are the signal-theory vocabulary of receive-only research: spectrum and bandwidth, sampling with its aliasing and quantisation limits, modulation families classified by carrier property, and the I/Q representation unifying amplitude and phase. These concepts bound what observation can establish (structure, timing, reproducibility) and forbid (identity, intent, legitimacy). Lessons 02 and 02B now apply them to hardware selection and offline analysis, and Lesson 03 states the safety/legal boundary that keeps the whole module receive-only and authorised.

## 21. Research References

**Standards and technical specifications**

1. No 3GPP specification is cited directly in this foundation lesson; cellular applications of these concepts in later lessons are anchored in the specification families already verified in Modules 01–06 (e.g., TS 38.300 for NR structure at property level).

**Research context**

2. SDR and signal-processing concepts are documented in the open-source tool ecosystems evaluated theoretically in Module 13 (e.g., GNU Radio documentation). Passive cellular measurement studies using these methods are reviewed with full, verified citations in Modules 09 and 15. Exact bibliographic details are consolidated in `REFERENCES.md` when that document is completed.

---

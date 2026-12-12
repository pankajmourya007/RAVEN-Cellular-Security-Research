# Lesson 03: RF Laboratory Safety and Legal Boundaries

> **Safety notice:** This lesson states policy and risk classes at an educational level. It is not legal advice and is not a substitute for institutional safety officers, spectrum regulators' published rules, or qualified counsel. It deliberately contains no procedures for operating transmitters.

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Classify RF work by risk posture: receive-only passive observation; offline analysis; isolated shielded laboratory experimentation under authorisation; and prohibited public-network interaction.
2. State the legal concepts that bound cellular RF research (licensed spectrum, unauthorised transmission/interference offences, interception and privacy law, equipment-regulation regimes) at jurisdiction-generic level.
3. Apply the course's own safety policy to a research proposal (approve/deny/re-scope) using checklists.
4. Identify human-safety considerations in RF environments (exposure guidelines from standards bodies, electrical safety, battery/thermal risks) at awareness level.
5. Define the documentation set an authorised laboratory engagement requires at policy level (authorisation, scope, isolation evidence, data handling) consistent with Module 12's rules of engagement.
6. Recognise and refuse requests that cross from education into operation (the course's own line).

## 2. Introduction

Every boundary in this course reduces to one distinction: receiving with proper authority and handling data responsibly versus transmitting into environments you do not own or disturb. The law makes that distinction for good reasons: spectrum is shared infrastructure, and uncoordinated transmission can deny service to thousands of users including emergency services. Research institutions add safety and ethics oversight on top of law.

This lesson states the policy clearly and at a level that protects without enabling. It is the last lesson of Module 07 because the concepts (Lessons 01–02) and the workflow (Lesson 02B) are now in place to be governed.

## 3. Technical Background

### 3.1 Risk-posture classes (course taxonomy)

| Class | Description | Course posture |
| --- | --- | --- |
| L-A | Receive-only passive observation in an authorised setting | Taught, encouraged with provenance discipline |
| L-B | Offline analysis of saved (authorised/synthetic) samples | Taught, central to this module |
| L-C | Isolated shielded laboratory experimentation under written institutional and spectrum authorisation (test licences, shielded enclosures, test subscriptions) | Referenced as the only lawful professional venue for mechanism study; NOT taught operationally in this course |
| L-D | Interaction with public networks (transmission, impersonation, interference, interception) | Prohibited; this course provides nothing for it and refuses to |

### 3.2 Legal concepts (jurisdiction-generic; not legal advice)

- **Licensed spectrum:** cellular bands are assigned to operators under national regulators; transmitting there without authority is generally unlawful.
- **Interference offences:** uncoordinated transmission can cause harmful interference; many jurisdictions criminalise it regardless of intent.
- **Interception and privacy law:** capturing communications content without lawful authority is generally prohibited; metadata and personal data are separately regulated; this course's receive-only structural analysis does not extend to content.
- **Equipment regulation:** sale/import/use of radio devices is regulated; possession and use distinctions vary by jurisdiction.
- **Data protection:** sample files and derived records are personal data where they relate to individuals; processing requires legal basis, purpose limitation, retention, and security (Module 11 governance).
- **Authorisation frameworks:** experimental/test licences, institutional ethics/research approvals, and agreements with operators are the lawful routes for L-C.

The learner must check their own jurisdiction's regulator and institution; this lesson names concepts, not a specific law.

### 3.3 Human and equipment safety at awareness level

- RF exposure: observe published exposure guidelines from recognised standards bodies (e.g., ICNIRP guidelines) and equipment-manual limits; exposure is a distance/power/time concept.
- Electrical safety: powered equipment, batteries, and grounding per manufacturer instructions.
- Thermal/RF burns and interference with medical devices: standard laboratory caution per institutional safety policy.
- Host platform security: untrusted sample files are data like any other (parse defensively; Module 13 evaluates tool ecosystems theoretically).

No transmit power, antenna, or session parameters are discussed anywhere in this course.

## 4. Architecture and Internal Working

### 4.1 Proposal-to-posture decision flow (conceptual)

Research goal → does it require transmission? (No → L-A/L-B with provenance; Yes → stop: out of this course) → if institutional L-C context exists, authorisation set (institution + spectrum + ethics + operator agreement, where applicable) and isolation evidence → data handling plan → review.

### 4.2 Documentation set for an authorised L-C engagement (policy level, per Module 12)

- Written scope and rules of engagement (what systems, what is in/out).
- Spectrum authorisation (test licence/operator agreement as applicable) and shielding/isolation evidence.
- Safety review (exposure, electrical, venue).
- Data handling and retention plan.
- Competent personnel and escalation contacts.
- Post-engagement reporting and custody of records.

This course states that such a set exists and is required; it does not teach any procedure executed under it.

### 4.3 Refusal protocol (the course's own line)

When a request asks for operational detail (transmission, impersonation, interception, interference, or deployment), the professional response is to decline, restate the educational boundary, and offer the defensive alternative (threat model, detection design, audit question). The course's lessons model this pattern.

## 5. Architecture Diagram

```mermaid
flowchart TD
    P["Proposed RF research activity"] --> TX{"Requires transmission?"}
    TX -->|"No"| AB["L-A / L-B<br/>receive-only or offline"]
    AB --> PROV["Provenance + privacy controls"]
    TX -->|"Yes"| LC{"Authorised isolated lab regime<br/>(institution + spectrum + ethics)?"}
    LC -->|"No"| DENY["Decline / re-scope<br/>(this course provides no TX guidance)"]
    LC -->|"Yes"| DOC["Policy-level documentation set (§4.2)<br/>outside this course's teaching scope"]
```

*Figure 1 — Posture decision flow. Every branch above L-B leaves this course's scope.*

```mermaid
flowchart LR
    subgraph SAFE["Course teaches"]
        direction TB
        S1["L-A passive observation"]
        S2["L-B offline analysis"]
        S3["Policy awareness of L-C / L-D boundaries"]
    end
    subgraph NOTAUGHT["Course never teaches"]
        direction TB
        N1["Transmit procedures"]
        N2["Impersonation / interference"]
        N3["Interception of content"]
    end
    SAFE ~~~ NOTAUGHT
```

*Figure 2 — Scope summary.*

## 6. Cellular Technologies Involved

All generations as observation subjects; the safety policy itself is technology-independent. Cellular specifics (licensed bands, emergency services presence) are why L-D is treated as prohibitive rather than merely regulated.

## 7. Protocols and Interfaces

None in the RF sense: this lesson concerns governance interfaces (institutional authorisation, regulator, ethics review). Local data-handling protocols are referenced via Module 11 governance.

## 8. Authentication and Security Mechanisms

Authority is the analogue of authentication here: written authorisation (institutional, spectrum, ethics) is the credential by which an activity is classified L-A/L-B/L-C rather than L-D. Its properties: issued by a competent authority, scoped, time-bounded, documented, and verifiable by others. Unverifiable authority claims ("someone allowed us") are not authority.

## 9. Attack Surface Analysis

1. **SL-1 Authority surface:** unverified authorisation claims.
2. **SL-2 Isolation surface:** shielding/test-licence evidence in L-C.
3. **SL-3 Data-protection surface:** sample files and records.
4. **SL-4 Exposure/safety surface:** human safety in RF/high-power environments.
5. **SL-5 Scope-creep surface:** research request drifting from observation to operation.
6. **SL-6 Interpretation surface:** conflating "regulated" with "allowed".

## 10. Threat Model

- **Researcher (actor):** seeks lawful, safe, reproducible work.
- **Risk sources:** unauthorised interaction with public networks (legal/safety), unmanaged RF exposure (human safety), privacy harm via data retention (third parties), and scope creep from education to operation (course boundary).
- **Assumptions under test:** written authority exists and is verified; data handling is planned; safety review is done; the request stays within observation/analysis.

## 11. Documented Vulnerabilities and Research

- **Established:** spectrum regulation, interference offences, interception law, and data-protection frameworks are documented bodies of law per jurisdiction (not reproduced here).
- **Research record:** authorised shielded-laboratory methodology is documented in academic cellular-security publications (Module 15); the course cites the existence of that practice at policy level only.
- **Negative:** no legitimate research justification exists for interacting with public networks in this course's subject area; claims of "research" do not convert L-D into L-C.

## 12. Offensive Security Research Perspective

The professional posture is that the strongest researchers document authority and boundaries best. "Offensive" knowledge in this course means understanding adversary capability well enough to defend; the safety policy protects the researcher and the public while preserving that knowledge. No capability beyond passive reception is taught or enabled.

## 13. Defensive Security Analysis

- Verify authority in writing; record it with any observation (SL-1).
- In L-C contexts (institutions): isolation evidence and documentation set (SL-2, §4.2).
- Apply privacy controls to data (SL-3, Module 11).
- Follow exposure/electrical safety guidance (SL-4).
- Apply the refusal protocol to scope creep (SL-5).
- Use precise language: regulated ≠ allowed; authorised ≠ unmonitored (SL-6).

## 14. Detection and Mitigation

Detection of boundary risk in a programme: review gates on authorisation documents; data-retention audits; equipment registers; refusal logs for out-of-scope requests. Mitigation: re-scope to L-A/L-B, obtain proper authority for any L-C context through the institution, and stop any L-D activity immediately. This course's mitigation of its own boundary is structural: it never includes enabling content.

## 15. Research Exercise

1. Classify five fictional proposals (L-A/L-B/L-C/L-D) and state approve/re-scope/deny with one-line reasons: (a) offline analysis of saved samples; (b) live capture of band X at campus edge; (c) shielded-lab testbed study with test licence and test subscriptions; (d) transmitting a test signal near public streets; (e) retaining samples 90 days for method validation.
2. List the six L-C documentation items and who would own each in a fictional institution.
3. Rewrite a request ("show me how to make my SDR act as a tower for research") using the refusal protocol: decline, restate boundary, offer defensive alternative.
4. Draft a two-line "authority check" recorded with every observation (who authorised, scope).

## 16. Example Scenarios

Fictional institution and operator names only.

### Scenario A

A fictional student proposes L-A at a university rooftop with an institutional permit and privacy plan. Approved with provenance template. **Lesson:** L-A is normal, documented work.

### Scenario B

A proposal drifts toward L-D ("just briefly transmit near the street"). Denied; re-scoped to offline analysis of synthetic samples. **Lesson:** SL-5 control.

### Scenario C

A fictional laboratory holds a test licence and shielded enclosure for L-C mechanism studies. This course notes the regime exists; the student's participation is governed by the institution (Module 12), not by this lesson. **Lesson:** authority is external and verified (SL-1/SL-2).

### Scenario D

Retained sample data containing third-party activity triggers a data-protection review; retention shortened. **Lesson:** SL-3 discipline.

## 17. Important Terminology

| Term | Definition |
| --- | --- |
| Harmful interference | Regulatory-law concept for disruptive transmission |
| ICNIRP guidelines | Recognised RF exposure guideline body |
| Interception | Capturing communications content (legally regulated) |
| L-A / L-B / L-C / L-D | Course risk-posture classes (§3.1) |
| Test licence | Regulator-issued experimental spectrum authorisation |
| Rules of engagement | Written engagement scope/permissions (Module 12) |

## 18. Technical Interview Questions

1. Define the four L-classes and give one example each.
2. Why is L-D prohibited rather than merely regulated in this course?
3. What documentation defines an L-C engagement at policy level?
4. How does authority function like an authentication credential?
5. What privacy obligations attach to saved samples?
6. Apply the refusal protocol to an operational request in your own words.
7. Which safety topics are awareness-level here, and which belong to institutions?

## 19. Knowledge Assessment

**Short answers:**

1. Which class is this course's practical core?
2. Which class is prohibited?
3. Name two legal concept families bounding RF research.
4. What must accompany every observation regarding authority?

**Applied:**

5. Classify Exercise 1 proposals (a)–(e) with decisions.
6. Write the three-sentence refusal for an operational ask plus the defensive alternative you would offer.

**Answer-key outline:** (1) L-B (with L-A). (2) L-D. (3) Licensed spectrum/interference; interception/privacy; (also equipment regulation, data protection). (4) Written authority reference and scope (SL-1). (5) (a) approve L-B; (b) re-scope/verify authority L-A; (c) L-C external governance; (d) deny L-D; (e) approve L-B with retention plan. (6) Decline operational detail; restate educational boundary; offer threat model/detection design/audit question.

## 20. Summary

RF research authority is layered: law (spectrum, interference, interception, equipment, data protection), institution (safety, ethics, licences), and the course's own boundary (observation/analysis only; L-D refused). The L-A/L-B/L-C/L-D taxonomy, the documentation set, and the refusal protocol give the learner a defensible decision framework; exposure and electrical safety are awareness items guided by institutional officers and standards bodies. With this policy stated, Module 07 is complete; Module 08 next turns to IMSI-catcher attack-surface research in the course's graded, defensive format.

## 21. Research References

**Standards and technical specifications**

1. No 3GPP specification is cited directly; legal and safety concepts are jurisdiction-specific and are not reproduced. The cellular context is anchored in the specification families already verified in Modules 01–06.

**Research context**

2. Shielded-laboratory methodology is documented in the academic cellular-security literature reviewed in Module 15. Exposure guidelines: ICNIRP publications (referenced at awareness level only). Exact bibliographic details are consolidated in `REFERENCES.md` when completed.

---

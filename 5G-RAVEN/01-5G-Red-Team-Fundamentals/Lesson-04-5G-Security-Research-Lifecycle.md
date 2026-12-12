# Lesson 04: 5G Security Research Lifecycle

## 1. Learning Objectives

Trace a security claim from first hypothesis to a graded, reproducible finding. Identify where authorization, evidence preservation and disclosure obligations enter the process. Decide, for a given claim, which lifecycle stage it has actually reached.

## 2. Introduction

A researcher employed by a fictional operator vendor, Northstar Mobile, notices that an internal design note assumes every discovered network service may be invoked by its consumer. The note is wrong as a description of TS 29.500 service realization, where discovery and operation authorization are separate decisions. The researcher’s task is not to “test the network”; it is to move a concern through a disciplined lifecycle: state the property, gather the right class of evidence, grade the result, and route it to the owner who can act.

## 3. Technical Background

Security research in a regulated, safety-sensitive sector differs from generic software testing in three ways. First, the systems are specified by a public standards process, so many hypotheses can be evaluated against specification text before any implementation is involved. Second, the assets include live subscriber service, so evidence gathering itself is constrained by authorization and service-continuity obligations. Third, findings frequently implicate multiple parties — device, radio vendor, core vendor, operator, roaming partner — so the lifecycle must record provenance carefully enough for each party to check the claim. The lifecycle below is the course standard defined in RESEARCH-METHODOLOGY.md, applied end to end.

## 4. Architecture and Internal Working

The lifecycle has seven stages. **Hypothesis:** a checkable security property is stated, with its specification basis and cohort definition. **Specification analysis:** the relevant 3GPP clauses are read and the property is compared with specified behavior; outcomes are limited to confirmed alignment, specification ambiguity, or a design concern. **Evidence collection:** records are gathered under the written scope, with provenance, completeness and correlation keys recorded. **Analysis and grading:** observations are interpreted against the property and assigned an evidence grade. **Validation:** where authorized and safe, the claim is checked against an identified implementation and version; where not authorized, the limitation is recorded instead. **Reporting and disclosure:** findings are written for the party who can remediate, with severity basis and retest criteria; public disclosure follows the affected vendor’s and coordinator’s processes. **Retest and closure:** remediation is verified with fresh evidence under the original scope; closure requires evidence, not correspondence.

## 5. Architecture Diagram

```mermaid
flowchart LR
  H[Hypothesis: checkable property] --> S[Specification analysis]
  S --> E[Scoped evidence collection]
  E --> A[Analysis and evidence grading]
  A --> V[Authorized validation or recorded limitation]
  V --> R[Reporting and disclosure]
  R --> T[Retest and closure]
  T -. new evidence .-> H
```

## 6. Protocols and Interfaces Involved

The lifecycle is protocol-agnostic, but its evidence differs by interface family. NAS and RRC procedures produce procedure-level records tied to security-context state. SBI operations produce producer decision records tied to consumer identity and operation name. Interconnect signaling produces peer-assertion records tied to partner agreements. At every stage, the record must name the interface and operation; a lifecycle artifact that says only “the 5G network” cannot be checked.

## 7. Security Mechanisms

Two mechanisms protect the lifecycle itself. Authorization defines what evidence may be collected, from which systems, with what data minimization; it is obtained before collection, not rationalized afterward. Provenance recording — source function, export interval, version, correlation keys — is what allows a later reviewer to reproduce or refute the interpretation. In the Northstar example, the design-note error is a specification-analysis catch: TS 29.500 and TS 33.501 separate discovery from producer authorization, so the hypothesis never needs implementation testing to be resolved as a documentation defect.

## 8. Attack Surface Analysis

The lifecycle applies to surfaces in ATTACK-SURFACE-MAP.md. Each surface contributes its evidence class: procedure outcomes at the NAS boundary, producer decisions at the SBI boundary, peer-assertion records at the interconnect boundary. A claim that cannot name its surface and evidence class has not completed the hypothesis stage, whatever tooling produced it.

## 9. Threat Model

Misapplication of the lifecycle is itself a risk. A team that skips specification analysis may spend its authorization testing behavior the standard never required. A team that records incomplete correlation may attribute an operational event to a hostile actor. A team that assigns CVEs or severity scores to synthetic scenarios corrupts the vulnerability record for every later reader. The mitigations are procedural: the stage gates in section 4, applied in order, with limitations recorded rather than smoothed over.

## 10. Documented Vulnerabilities and Research

The formal analysis of 5G AKA by Basin and colleagues illustrates the specification-analysis stage at research depth: security goals were stated formally, checked against the specification text of the analyzed release, and reported with the assumptions made explicit. Its findings are graded as academically demonstrated results about that model and release. Transfer to a later release, or to a product, requires new work at the specification and validation stages respectively. The Common Vulnerabilities and Exposures (CVE) Program and vendor advisories supply the records that confirmation-stage claims depend on; a lifecycle artifact that cites a CVE must cite the actual record and affected versions.

## 11. Red Team Research Perspective

Work the stages in order and let each stage kill weak claims cheaply. Most incorrect telecom findings die at specification analysis, where the standard already answer the question, or at evidence collection, where the export turns out not to contain the record the claim needs. The expensive mistake is validating first and reading later: test activity consumes authorization, creates service risk, and still ends in a dispute about what property was being checked. Write the property, cite the clause, name the evidence, then decide whether any testing is authorized at all.

## 12. Detection and Defensive Controls

Operators sustain the lifecycle with controls that make evidence collectible and trustworthy: producer-side authorization logging by operation, registration-outcome monitoring separated by stage, log-integrity and time-synchronization discipline, and change records that let investigators explain operational spikes before attributing them. Defensive control effectiveness is itself a lifecycle claim and requires the same grading: a control described in design documents is a documented intent until decision records show it operating.

## 13. Research Exercise

**Objective.** Take one fictional claim through the lifecycle on paper. Use TS 29.500 for service realization and TS 33.501 clause 6 for SBI security mechanisms.

Claim: “Consumer C1, having discovered service S1 through the NRF, may invoke the fictional operation `subscriber-export`.”

1. State the checkable property this claim requires, and the specification clauses that decide it.
2. At which stage does the claim fail, and in which grade (potential weakness, theoretical, refuted by specification)?
3. What evidence would an authorized validation stage require that a policy review cannot supply?
4. Rewrite the claim at the grade the available evidence supports.

Expected result: the claim fails at specification analysis, because discovery does not confer operation authorization. The correct artifact is a design-note correction with an observation grade, not a vulnerability report. The exercise uses fictional identifiers and decides nothing about any deployed product.

## 14. Example Scenarios

A vendor advisory discloses a defect in a named network-function version, with affected versions and a fixed release. That claim enters the lifecycle already graded vendor-reported, and the operator’s task is exposure assessment and patch verification, not rediscovery. Contrast the internal claim in which an approval ticket is closed after a configuration review, with no decision records retained: closure by correspondence, graded as unverified, and reopened by the next incident review. The lifecycle distinguishes the two without additional tooling.

## 15. Important Terminology

*Lifecycle stage* means one of the seven phases in section 4. *Stage gate* means the condition that must be met to proceed. *Provenance* means the recorded origin, completeness and version of an evidence record. *Retest* means fresh verification evidence under the original scope after remediation.

## 16. Research References

- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*. [Specification history](https://www.3gpp.org/dynareport/29500.htm)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0, clause 6. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. Author manuscript v4, 10 January 2020. [Paper and publication record](https://arxiv.org/abs/1806.10360v4)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. General testing guidance; not 5G-specific normative guidance. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)
- CVE Program, CVE Records. Vulnerability records are cited only from the actual record for the identified product and version. [CVE website](https://www.cve.org/)

## 17. Technical Interview Questions

1. Which lifecycle stage resolves a claim that contradicts specification text, and what grade does the result carry?
2. Why must authorization precede evidence collection rather than follow analysis?
3. What distinguishes retest evidence from a closed change ticket?
4. A report cites a CVE identifier. What must accompany it for the citation to be checkable?

## 18. Knowledge Check

1. Can a claim skip specification analysis and proceed directly to validation? **No; stage order is hypothesis, specification, evidence, analysis, validation.**
2. Does closing a ticket confirm remediation? **No; closure requires fresh retest evidence.**
3. Is a vendor advisory claim graded the same as an independently reproduced issue? **No; each carries its own evidence grade.**

## 19. Summary

The research lifecycle turns a concern into a checkable artifact: property, clause, evidence, grade, validation or recorded limitation, disclosure, retest. In the Northstar case the lifecycle resolved the claim at the specification stage, cheaply and defensibly. Stages skipped are not saved effort; they are where incorrect telecom findings are manufactured.

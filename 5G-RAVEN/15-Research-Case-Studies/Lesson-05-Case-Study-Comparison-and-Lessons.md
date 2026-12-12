# Lesson 05: Case-Study Comparison and Lessons

## 1. Learning Objectives

Compare formal analysis, anonymity research, implementation validation, and incident analysis by evidence class and transfer limit.

## 2. Introduction

The case studies use different evidence. A formal model, an anonymity analysis, a CVE record, and an interconnect record cannot be ranked as if they answered one question. Comparison should preserve their distinct scopes.

## 3. Technical Background

Basin et al. provides formal analysis of 5G AKA. Nori analyzes SUCI anonymity with variable-length NSIs. Implementation records require actual CVE or advisory sources. Interconnect incidents require peer and local decision records. Each has different assumptions and conclusions.

## 4. Architecture and Internal Working

For each case, record question, system, version or model, evidence, grade, conclusion, limitations, and defensive action. Transfer to a new deployment requires new evidence.

## 5. Architecture Diagram

```mermaid
flowchart LR
  F[Formal analysis] --> C[Evidence-class comparison]
  P[Privacy research] --> C
  I[Implementation record] --> C
  S[Signaling records] --> C
  C --> L[Scoped lessons]
  L --> D[Defensive actions]
```

## 6. Protocols and Interfaces Involved

Relevant interfaces include NAS, AUSF/UDM support, SUCI representation, SBI, interconnect signaling, and management. Each case names its own interface and decision maker.

## 7. Security Mechanisms

Cross-cutting defenses include versioned evidence, minimization, authenticated peers, operation authorization, metadata controls, screening, monitoring, retesting, and responsible disclosure.

## 8. Attack Surface Analysis

| Case | Evidence grade | Transfer limit |
| --- | --- | --- |
| 5G AKA formal analysis | Academically demonstrated | Model and release |
| Nori SUCI analysis | Academically demonstrated | Identifier format and anonymity model |
| Implementation record | Confirmed or vendor-reported only with record | Product and version |
| Interconnect analysis | Depends on incident evidence | Peer agreement and local decisions |

## 9. Threat Model

The common error is evidence laundering: citing a formal or privacy result as product proof, or citing receipt as acceptance. Mitigation is explicit grade and scope.

## 10. Documented Vulnerabilities and Research

No case transfers automatically to a named operator or product. Basin et al. and Nori are academic analyses for their stated scopes. CVE-based implementation claims require authoritative records.

## 11. Red Team Research Perspective

Write a comparison table with columns for question, scope, evidence, grade, conclusion, limitation, and required next evidence. Keep unknowns visible.

## 12. Detection and Defensive Controls

Operators can use cross-case lessons to review authentication assumptions, SUCI provisioning, metadata retention, API authorization, interconnect screening, and retest discipline.

## 13. Research Exercise

**Objective.** Build a comparison for four synthetic reports. Use RESEARCH-METHODOLOGY.md.

| Report | Claim |
| --- | --- |
| A | “Formal model found an assumption gap” |
| B | “SUCI anonymity was poor in one identifier format” |
| C | “A CVE exists for product X” (no record supplied) |
| D | “Partner assertion caused an outage” |

Assign grade and next evidence for each. C must remain unverified; D must distinguish receipt from acceptance.

## 14. Example Scenarios

If a stakeholder asks which case proves 5G is insecure, the answer is none. Each case supports a bounded conclusion about a specified model, mechanism, record, or boundary.

## 15. Important Terminology

*Evidence laundering* means transferring a claim to a stronger category than its source supports. *Transfer limit* means the conditions that prevent applying a result elsewhere. *Scoped lesson* means a conclusion limited to stated evidence.

## 16. Research References

- David Basin et al., *A Formal Analysis of 5G Authentication*, ACM Conference on Computer and Communications Security, 2018. [Paper record](https://arxiv.org/abs/1806.10360v4)
- John Preuß Mattsson and Prajwol Kumar Nakarmi, *Nori: Concealing the Concealed Identifier in 5G*, ARES ’21. [Paper record](https://arxiv.org/abs/2105.10440v2)
- CVE Program, *CVE website*. [CVE Program](https://www.cve.org/)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. Why cannot case studies be ranked by “severity” alone?
2. What is evidence laundering?
3. What evidence transfers a privacy result to a deployment?

## 18. Knowledge Check

1. Academic result equals product finding? **No.**
2. Receipt equals acceptance? **No.**
3. Missing CVE record may be filled by assumption? **No.**

## 19. Summary

Case studies teach method when their evidence class, scope, and transfer limits remain attached. Cross-case lessons inform defense; they do not merge into a single vulnerability claim.
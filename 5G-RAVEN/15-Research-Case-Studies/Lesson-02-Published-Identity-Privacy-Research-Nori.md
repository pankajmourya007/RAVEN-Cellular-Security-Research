# Lesson 02: Published Identity-Privacy Research — Nori

## 1. Learning Objectives

Explain the Nori paper’s SUCI anonymity result, its variable-length identifier scope, and its padding recommendation without treating it as a product vulnerability.

## 2. Introduction

SUCI was introduced to conceal the permanent subscription identifier. Mattsson and Nakarmi examined whether SUCI provides anonymity when the underlying identifier has variable length. Their result is a focused identity-privacy case study.

## 3. Technical Background

The Subscription Concealed Identifier (SUCI) conceals the Subscription Permanent Identifier (SUPI). The paper analyzes SUCI with variable-length Network Specific Identifiers (NSI). Its abstract states that, when applied to real-world name-length data, SUCI provided only 1-anonymity in the analyzed setting, meaning individual subscribers could be identified and tracked in that model.

## 4. Architecture and Internal Working

The UE presents SUCI during applicable initial registration. The home network deconceals it to recover SUPI. The paper’s concern is information revealed by identifier length in the analyzed variable-length NSI setting, not a claim that every SUPI format behaves identically.

## 5. Architecture Diagram

```mermaid
flowchart LR
  UE[UE] -->|SUCI| SN[Serving network]
  SN -->|Home processing| HN[Home network]
  HN -->|Recover SUPI internally| SUB[Subscription record]
  LEN[Length-related observable] -.-> AN[Anonymity analysis]
```

## 6. Protocols and Interfaces Involved

NAS conveys SUCI during applicable initial procedures. Home-network processing recovers SUPI. The analyzed variable-length condition is part of the 5G standard according to the abstract.

## 7. Security Mechanisms

The authors recommend standardizing and recommending a SUCI padding mechanism before variable-length identifiers become more common. They also propose an improved padding scheme intended to achieve a given anonymity level with less message expansion.

## 8. Attack Surface Analysis

| Surface | Paper’s scope | Evidence still required |
| --- | --- | --- |
| SUCI representation | Length-related anonymity analysis | Deployment configuration |
| Variable-length NSI | Analyzed condition | Identifier format evidence |
| Home deconcealment | Authorized processing | Access-control evidence |
| Subscriber tracking | Modelled anonymity result | Deployment-specific observation |

## 9. Threat Model

An observer able to use length-related information may reduce anonymity in the analyzed setting. Prerequisites and impact depend on identifier format, padding, provisioning, and observation position. The paper does not establish that a named operator exposes subscribers.

## 10. Documented Vulnerabilities and Research

Evidence grade: academically demonstrated anonymity analysis for the paper’s stated SUCI/NSI scope. The arXiv record lists ARES ’21 and DOI 10.1145/3465481. No product, operator, affected version, or CVE is established by the abstract.

## 11. Red Team Research Perspective

State identifier format, padding behavior, name-length dataset scope, anonymity definition, and release. Do not generalize the result to IMSI-format SUPIs or fixed-length identifiers without analysis.

## 12. Detection and Defensive Controls

Operators verify SUCI provisioning, home public keys, padding policy where applicable, temporary-identity handling, and retained metadata. Research uses synthetic identifiers only.

## 13. Research Exercise

**Objective.** Rewrite three claims correctly. Use the paper abstract.

| Overclaim | Correct statement |
| --- | --- |
| “SUCI never protects privacy” | “The analyzed variable-length NSI setting had poor anonymity in the paper’s model” |
| “Operator X exposes SUPIs” | “Deployment exposure is unknown without configuration evidence” |
| “Padding solves all metadata” | “Length is one observable; other metadata requires separate controls” |

## 14. Example Scenarios

If an assessment uses fixed-length IMSI-format identifiers, cite the Nori result only as related SUCI research and analyze that format separately.

## 15. Important Terminology

*SUCI* means Subscription Concealed Identifier. *NSI* means Network Specific Identifier. *1-anonymity* means the analyzed identifier does not hide a subject among others in the paper’s setting. *Padding* means adding data to reduce length information.

## 16. Research References

- John Preuß Mattsson and Prajwol Kumar Nakarmi, *Nori: Concealing the Concealed Identifier in 5G*, ARES ’21; arXiv:2105.10440v2, submitted 21 May 2021 and revised 14 June 2021. [Paper record](https://arxiv.org/abs/2105.10440v2)
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)

## 17. Technical Interview Questions

1. What condition did Nori analyze?
2. What mitigation did the authors recommend?
3. Why is this not automatically an operator vulnerability?

## 18. Knowledge Check

1. SUCI result applies to every format without comparison? **No.**
2. Padding addresses length information? **Yes, in the paper’s proposal.**
3. Paper establishes a CVE? **No.**

## 19. Summary

Nori shows that a concealment mechanism must be evaluated for side channels such as length in its specific identifier setting. Scope and assumptions determine transfer.
# Lesson 02: Test USIMs and Isolated Benches

## 1. Learning Objectives

Describe test USIM purpose, isolated bench boundaries, and evidence limits. Use synthetic subscription data only.

## 2. Introduction

A fictional authorized bench uses a test USIM and isolated equipment. No public network connection is required to study identity and authentication records conceptually.

## 3. Technical Background

A test USIM is a programmable or operator-issued test credential for authorized environments. It stores subscription and authentication material under controlled issuance. Isolated benches separate experimental systems from production and public networks.

## 4. Architecture and Internal Working

A test device, RAN simulator or authorized test radio, and a test core may be connected through conducted, shielded, or host-only paths. Each component records its own outcome. Synthetic identities avoid real subscriber data.

## 5. Architecture Diagram

```mermaid
flowchart LR
  TUSIM[Test USIM] <--> DEV[Test device]
  DEV <--> RAN[Isolated RAN component]
  RAN <--> CORE[Isolated test core]
  ISO[Network isolation and containment] <--> DEV
  ISO <--> RAN
  ISO <--> CORE
```

## 6. Protocols and Interfaces Involved

NAS, RRC, NGAP, PFCP, GTP-U, and SBI may be represented in an authorized test environment. Their records remain environment-specific.

## 7. Security Mechanisms

Controlled credential issuance, isolation, shielding or conducted links, access control, logging, and synthetic data protect people and production networks.

## 8. Attack Surface Analysis

| Bench element | Purpose | Limit |
| --- | --- | --- |
| Test USIM | Authorized authentication testing | Environment-specific |
| Test device | UE behavior observation | Not a subscriber device claim |
| Isolated core | Procedure outcome records | Simulator differences possible |
| Containment | Prevent public interaction | Must be verified |

## 9. Threat Model

Accidental connection to public infrastructure or use of real credentials creates legal and privacy risk. Mitigation is written authorization, isolation checks, and synthetic data.

## 10. Documented Vulnerabilities and Research

A test-bench result does not prove deployed-network behavior. Basin et al. remains formal academic analysis.

## 11. Red Team Research Perspective

Record authorization, isolation method, component versions, synthetic identities, and evidence provenance. Never use real subscriber credentials in course exercises.

## 12. Detection and Defensive Controls

Facilities inventory test credentials, monitor bench access, verify isolation, and destroy or archive artifacts under policy.

## 13. Research Exercise

**Objective.** Design a paper-only isolated bench plan. Use RESEARCH-METHODOLOGY.md.

Fields: authorized purpose, components, isolation method, synthetic identity scheme, records retained, stop conditions, and limitations. Do not connect equipment.

## 14. Example Scenarios

If a simulator accepts registration, report the simulator outcome only. Do not claim operator acceptance or production behavior.

## 15. Important Terminology

*Test USIM* means a credential issued for authorized testing. *Isolated bench* means a contained environment separated from public networks. *Synthetic identity* means a fictional identifier.

## 16. Research References

- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0. [Security specification](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf)
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0. [Architecture specification](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf)
- National Institute of Standards and Technology (NIST), SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. [Publication record](https://csrc.nist.gov/pubs/sp/800/115/final)

## 17. Technical Interview Questions

1. What is a test USIM?
2. Why isolate the bench?
3. What does simulator success prove?

## 18. Knowledge Check

1. Test USIM authorizes public access? **No.**
2. Simulator equals deployed network? **No.**
3. Real credentials required for course design? **No.**

## 19. Summary

Test USIMs and isolated benches support authorized, synthetic research. Their results remain environment-specific.
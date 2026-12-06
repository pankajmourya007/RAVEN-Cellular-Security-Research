# Lesson 02: Privacy-Preserving Measurement

## 1. Learning Objectives

Learners will define a measurement question with a limited purpose, identify privacy and re-identification risks in telecom-derived measurements, compare aggregation and noise at a conceptual level, explain utility and privacy trade-offs, and design a fictional offline measurement exercise that avoids personal data and unsupported claims.

## 2. Introduction

Security and reliability research often needs measurements: counts, rates, distributions, or changes over time. In telecom contexts, even measurements that omit names can reveal subscriber behavior, location, service use, or rare events when they are detailed or linkable. Privacy-preserving measurement begins with asking whether the question needs personal data at all. It then minimizes collection, controls access and retention, and chooses aggregation or formal privacy methods appropriate to the purpose and threat model. This lesson is conceptual and uses only fabricated paper examples; it does not collect, query, or process live network or subscriber data.

## 3. Technical Explanation

Start with a precise research or defensive question, the decision it supports, the approved population and time period, and the minimum fields needed. Data minimization may eliminate identifiers, precise timestamps, and location attributes before analysis. Aggregation summarizes groups, but it does not automatically make data anonymous: small groups, rare events, repeated overlapping queries, and auxiliary information can enable singling out or inference. Suppression and minimum group-size rules can reduce some risks but may affect utility and can be vulnerable to differencing if queries are repeated.

Pseudonymization replaces direct identifiers with tokens but retains linkability when tokens are stable or a mapping exists. It is not equivalent to anonymization. Coarsening time or geography can reduce precision but may not remove uniqueness. Random noise can obscure individual contributions; formal approaches such as differential privacy provide a mathematical framework for bounding how much a single record can influence an output under stated assumptions. Such guarantees depend on correctly defined privacy units, adjacency, contribution bounds, parameters (including privacy budget), implementation, and composition across releases. Noise reduces accuracy, especially for small groups, and cannot repair inappropriate collection, insecure storage, invalid measurement design, or undocumented purpose. A numerical privacy guarantee is not a blanket legal or ethical approval.

Threat modeling should consider who can access raw or derived data, query capabilities, repeated releases, auxiliary datasets, retention, and likely harm from inference. Document data provenance, transformations, aggregation, suppression, noise and parameters when applicable, utility limitations, access, and retention. Use synthetic data for teaching and early logic tests. Synthetic results can demonstrate a method’s mechanics but cannot establish production prevalence, behavior, or privacy protection of a real deployment.

## 4. Internal Working

The study owner documents the purpose and asks whether an aggregate or synthetic input suffices. A data steward identifies lawful, authorized sources and the minimum necessary fields; privacy reviewers assess identifiability, group size, linkability, query/release risk, access, and retention. Analysts document transformations and measure utility as well as privacy loss, including the assumptions of any formal method. Reviewers test edge cases such as rare groups, repeated queries, and missing values using synthetic fixtures. A designated owner approves any real-data activity through a separate governance process. This lesson’s worksheet remains entirely offline and fictional.

## 5. Architecture Diagram

```mermaid
flowchart LR
  Q[Purpose-limited measurement question] --> MIN[Minimize fields and scope]
  SYN[Synthetic fixture for learning] --> DESIGN[Offline method and utility review]
  MIN --> GOV[Authorization and privacy review]
  GOV --> TRANS[Approved aggregation / suppression / noise design]
  TRANS --> QC[Document assumptions, limits, and release risk]
  DESIGN --> QC
  QC --> OUT[Minimized aggregate result and cautious interpretation]
  RAW[Identity-level or precise location data] -. avoid unless separately necessary and approved .-> MIN
  LIVE[Live data collection] -. not part of this lesson .-> GOV
```

## 6. Protocols Involved

The lesson concerns measurement design rather than a specific network protocol. In separately authorized research, source metrics might describe functions or procedures defined in 3GPP TS 23.501, TS 23.502, or related specifications, but field semantics and granularity depend on implementation and release. A protocol specification does not define whether a measurement is lawful, necessary, anonymous, or safe to release. This lesson includes no protocol data, messages, live collection methods, or endpoints.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No UE, SIM, RAN, 5G Core, radio, server, or network connection is required. No real subscriber or operational measurement data is used.

## 8. Software and Tools

Use a pencil, document editor, or offline spreadsheet to complete the fictional measurement design worksheet. No privacy-analysis software, database, analytics platform, network tool, external service, or upload is needed. Do not query, import, transform, or share production data. Any separately authorized real-data measurement requires documented governance, privacy and security review, access controls, retention limits, and approved tooling.

## 9. Real-World Applications

Privacy-aware measurement can support service reliability research, security control evaluation, aggregate trend analysis, and accountable reporting while reducing exposure of individuals. Properly designed statistical outputs can answer useful questions with less granular source data. Formal privacy techniques can help quantify certain disclosure risks for repeated releases when assumptions and accounting are valid. The method must match the decision and data; aggregate statistics may be adequate for one question and inadequate for another. Results should communicate uncertainty and avoid claims beyond the measured population and period.

## 10. Security Risks

Fine-grained or repeated measurements may reveal individual presence, mobility, behavior, or service usage. Stable pseudonyms permit linkage; rare combinations and small groups can identify people. Differencing multiple aggregates may recover suppressed values. Poorly specified privacy units or contribution bounds can invalidate formal guarantees; incorrect budget accounting across releases can overstate protection. Excessive noise may make findings misleading, while insufficient noise may leave unacceptable disclosure risk. Derived datasets, query outputs, screenshots, and reports can leak sensitive information. Research outputs may be repurposed beyond their original purpose or mistaken as representative of all users.

## 11. Detection and Defense

Define the question, approved purpose, population, privacy unit, and decision before selecting data or method. Prefer synthetic inputs or coarse aggregates; remove direct and indirect identifiers, precise time/location, and unnecessary joins. Assess minimum group sizes, rare categories, repeated-query differencing, auxiliary information, and release audience. Apply suppression or noise only with documented rationale and evaluate both privacy risk and utility. For differential privacy, specify the adjacency relation, contribution limits, mechanism, parameters, composition/accounting, and release policy; obtain qualified review and do not claim guarantees beyond those assumptions. Restrict raw and derived data access, use retention and deletion rules, log authorized access, secure exports, and review public disclosures. Keep synthetic outputs clearly labeled and stop if real data or unclear authority is introduced.

## 12. Practical Lab

**Objective:** Design a privacy-preserving measurement for a fictional telecom-style dataset and identify re-identification, differencing, and utility limitations without using real data.

- **Required hardware:** Paper worksheet or offline computer only; no telecom or network hardware.
- **Required software:** Text editor or spreadsheet; no analytics package or privacy tool.
- **Architecture:** Follow purpose → minimization → privacy review → aggregation/method choice → utility and release review in Section 5.
- **Setup requirements:** Use only invented case `PRIV-MEASURE-DEMO-01`. Fictional aggregate table: `GROUP-DEMO-A | period=DAY-DEMO-1 | event_count=12`; `GROUP-DEMO-B | period=DAY-DEMO-1 | event_count=3`; `GROUP-DEMO-C | period=DAY-DEMO-1 | event_count=unknown`. Mock note: group definitions and population denominator are unspecified; values are fabricated teaching counts, not subscriber records or operational rates. No identities, locations, transaction data, or production-derived values are included.
- **Safe instructions:** On paper, write one purpose-limited measurement question and identify the minimum fields needed to answer it. State why the denominator and group definitions are necessary, and preserve `unknown` as distinct from zero. Consider how a small group count and repeated overlapping queries could expose information; propose a qualitative mitigation such as coarser grouping, release review, or suppression, while noting utility trade-offs. Explain why a stable pseudonym would not be needed for this aggregate question. Optionally describe, without calculating or claiming a guarantee, what assumptions a differential-privacy design would need to specify (privacy unit, contribution bounds, mechanism, parameters, and release composition). Mark all data synthetic. Do not import data, query systems, identify people, or attempt linkage.
- **Expected output:** A short measurement specification, a minimal-field proposal, a privacy-risk and utility trade-off note, and a cautious interpretation of the supplied fictional table.
- **Analysis questions:** Why can aggregation still leak information? How might repeated overlapping outputs enable differencing? What is lost if rare groups are suppressed or coarsened? Why can a formal privacy parameter not by itself establish lawful or appropriate use?
- **Troubleshooting:** If learners infer an individual or precise behavior from a small count, return to the aggregate-only scope and document the risk. If the denominator or group meaning is missing, mark it unknown. If any real data is introduced, stop and follow the data owner’s handling process.
- **Security lessons learned:** Minimization and purpose limitation come first. Aggregation, suppression, and noise each have assumptions and utility costs; none makes unreviewed data collection safe by default.

## 13. Example Scenarios

A fictional report contains a rare category with a small count. A researcher recognizes that repeated reports with slightly different group boundaries could expose the suppressed contribution. They document the differencing risk, propose a coarser release and query review, and state that this may reduce analytical detail. They do not attempt to infer who contributed or claim that a particular privacy technique is sufficient without a defined threat model and review.

## 14. Important Terminology

Data minimization, aggregation, suppression, pseudonymization, anonymization, re-identification, differencing, privacy unit, contribution bound, differential privacy, adjacency, privacy budget, composition, utility, and release review.

## 15. Research References

- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- NIST SP 800-226, *Guidelines for Evaluating Differential Privacy Guarantees*: https://csrc.nist.gov/pubs/sp/800/226/final
- NIST SP 800-188, *De-Identifying Government Datasets*: https://csrc.nist.gov/pubs/sp/800/188/final
- Dwork, C. and Roth, A., *The Algorithmic Foundations of Differential Privacy*: https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- Applicable organizational privacy, research ethics, data governance, and retention policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. Why does aggregation not automatically make telecom measurements anonymous?
2. How can repeated releases create differencing risk?
3. What assumptions must be specified before a differential-privacy guarantee can be interpreted?
4. How would you balance privacy risk and measurement utility while avoiding unsupported claims?

## 17. Knowledge Check

1. Is a stable pseudonym equivalent to anonymous data? **Answer:** No; it can preserve linkability and allow re-identification.
2. Can small-group aggregates or repeated overlapping queries reveal sensitive information? **Answer:** Yes; group rarity and differencing can disclose contributions.
3. Does adding noise alone make any dataset safe and its use authorized? **Answer:** No; collection, purpose, assumptions, implementation, access, and governance still matter.
4. Does this lesson use real subscriber records? **Answer:** No; the exercise uses fictional values offline.

## 18. Summary

Privacy-preserving measurement begins with a defined purpose and data minimization. Aggregation, suppression, coarsening, and noise can reduce some disclosure risks, but each has assumptions, limitations, and utility costs; pseudonymization does not remove linkability. Formal privacy claims require careful definitions, accounting, and review and do not substitute for lawful governance. This lesson uses fictional data only and performs no live collection or analysis.
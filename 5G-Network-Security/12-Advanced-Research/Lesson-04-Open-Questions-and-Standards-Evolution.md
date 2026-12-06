# Lesson 04: Open Questions and Standards Evolution

## 1. Learning Objectives

Learners will explain how standards evolve, distinguish normative requirements from informative guidance and implementation choices, identify uncertainty in standards-related claims, track an issue using authoritative and versioned sources, and propose a safe, evidence-based research question without testing live networks.

## 2. Introduction

5G security is not a fixed checklist. 3GPP specifications evolve through releases, corrections, and change requests, while deployments adopt features and updates at different times. Standards describe agreed architecture, procedures, and requirements; they do not automatically prove how a product is implemented or how an operator configured it. Open questions can arise from evolving threat models, operational experience, interworking, privacy, automation, and assurance. Responsible research states what is known, what source and release support it, what remains uncertain, and what evidence would be needed. This lesson uses fictional issue-tracking examples and public-document concepts only; it involves no live system testing or subscriber data.

## 3. Technical Explanation

Standards development is organized across bodies and work groups. 3GPP specifications are developed through member contributions and technical work, and specifications are published with version and release information. A change request, meeting contribution, study item, or work item may propose or investigate a change, but its existence does not mean the proposal was adopted or that a deployed system implements it. Check document status, version, date, release, scope, and relevant clauses. For a claim about a requirement, consult the applicable normative text and distinguish terms such as “shall” or “should” according to the specification’s definitions; informative material and explanatory summaries may not create the same requirement.

An open question is not necessarily a vulnerability. It may be a research gap, an ambiguity, an interoperability concern, a deployment-dependent risk, or simply missing evidence. Formulate questions so they are falsifiable and bounded: identify the security property, assumed architecture, relevant release or feature, evidence required, and exclusions. Track competing explanations and uncertainty. Separate published facts, interpretation, and hypotheses, and avoid treating lack of public information as proof of absence or weakness.

Security assurance spans standards, implementation, configuration, operations, and governance. Conformance to a requirement does not establish that every deployment is secure; a deviation from a suggested practice does not alone establish exploitability. A standards review can compare a documented design with a cited requirement, but must be scoped to an applicable version and supported by authorized evidence. Sensitive implementation details should be handled through approved channels. Proposed tests against products or networks require separate written authorization, a defined scope, service-owner coordination, privacy review, and impact controls. They are outside this lesson.

## 4. Internal Working

The researcher records an issue statement, intended defensive value, scope, and evidence currently available. A reviewer verifies citations and checks the authoritative source’s exact version, status, release, clause, and normative or informative character. The team labels each entry as fact, interpretation, hypothesis, or unknown and records alternative explanations and confidence. An owner identifies what additional documentation or literature review could resolve the uncertainty safely. Any activity involving a real implementation is referred to an authorized governance process rather than inferred from the standards question. Changes in source versions create a dated update to the research record; obsolete citations remain traceable but are not presented as current requirements.

## 5. Architecture Diagram

```mermaid
flowchart LR
  Q[Bounded security question] --> SOURCE[Identify authoritative specification and release]
  SOURCE --> STATUS[Check version, status, clause, normative context]
  STATUS --> EVIDENCE[Separate published fact, interpretation, hypothesis, unknown]
  EVIDENCE --> REVIEW[Peer review and alternative explanations]
  REVIEW --> NEXT[Safe next step: literature or approved design review]
  NEXT --> REPORT[Versioned, scoped findings and limitations]
  LIVE[Live product or network test] -. requires separate authorization; not this lesson .-> NEXT
```

## 6. Protocols Involved

Standards topics may include 5GS architecture and procedures in 3GPP TS 23.501 and TS 23.502, security architecture in TS 33.501, and interworking or service-specific specifications. The applicable document and release depend on the question; specifications and work items change over time. A document title, release label, draft, or meeting contribution alone is insufficient to establish a normative requirement. Cite the exact approved version, status, and clause where possible. This lesson does not interpret protocol traces, exchange messages, or provide operational procedures.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No UE, SIM, RAN, core network, radio, SDR, server, or network connection is required. Do not connect to or probe a public, private, or operational mobile network.

## 8. Software and Tools

Use a document editor or spreadsheet to maintain a source and uncertainty register. The fictional lab can be completed entirely on paper. No scanner, protocol tool, test harness, external upload, or live standards portal is required. In separate research, consult official standards publications and versioned records under applicable organizational policy; record source metadata rather than relying on search snippets or unversioned summaries. Do not place confidential contributions or provider documents into unapproved services.

## 9. Real-World Applications

Standards-aware security research helps engineering teams prepare for feature adoption, assess documented requirements, identify gaps for future study, improve interoperability, and communicate with standards or industry groups. Tracking issue status and versions helps avoid stale recommendations and supports defensible architecture reviews. Explicit uncertainty prevents a preliminary proposal or a single deployment’s behavior from being misrepresented as a universal property of 5G.

## 10. Security Risks

Risks include relying on obsolete or draft text as if it were current normative guidance, misreading optional features as mandatory, conflating a specification with implementation behavior, or presenting a research hypothesis as a confirmed vulnerability. Overgeneralized claims may prompt unsafe changes, service disruption, or misplaced confidence. Uncoordinated testing can affect subscribers and availability. Publicly disclosing implementation details, credentials, or exploitable weaknesses can increase harm. Conversely, dismissing an issue because it is not explicitly addressed in a specification may ignore deployment or operational risks.

## 11. Detection and Defense

Maintain a source register with exact title, version, release, publication/status date, clause, and retrieval context. Prefer authoritative approved publications and confirm whether text is normative, informative, proposed, or superseded. Label evidence as fact, interpretation, hypothesis, or unknown; include counter-hypotheses and confidence. Scope claims to the architecture, implementation evidence, and version actually reviewed. Seek independent technical and standards review for consequential conclusions. Use responsible disclosure and approved coordination for sensitive findings. Do not infer vulnerability from ambiguity alone, and do not test real systems without separate written authorization, privacy and service-impact review, and change controls. If scope, source status, or ownership is uncertain, pause and seek clarification.

## 12. Practical Lab

**Objective:** Build a fictional standards issue register that distinguishes a published fact, a hypothesis, and an unknown, then draft a bounded and safe research question.

- **Required hardware:** Paper worksheet or offline computer only; no telecom or network hardware.
- **Required software:** Text editor or spreadsheet; no live-system testing or external upload.
- **Architecture:** Follow question → versioned source check → evidence classification → peer review → safe next step in Section 5.
- **Setup requirements:** Use fictional case `STD-TRACK-DEMO-01`. Fictional memo: “A hypothetical course team wonders whether two implementation profiles handle a privacy-related requirement consistently.” Mock source register entry: `DOC-DEMO-1 | title=Fictional 5GS Overview | release=R-DEMO | status=UNVERIFIED | clause=CLAUSE-DEMO`; it is not a real 3GPP citation. Mock notes: `FACT-DEMO: the memo contains the question`; `HYPOTHESIS-DEMO: profile differences may matter`; `UNKNOWN-DEMO: applicable normative text and implementation behavior have not been checked`. These are invented prompts, not findings about any standard or product.
- **Safe instructions:** On paper, rewrite the issue as a bounded question that names the property to investigate and identifies what must be verified before drawing a conclusion. Create a register with `statement`, `classification`, `source/version needed`, `confidence`, `alternative explanation`, and `safe next step`. Preserve the mock document’s unverified status; do not cite it as a real standard. Identify which authoritative document metadata would be needed (approved title/version, release, status/date, and relevant clause), and distinguish normative text from informative or proposed material. Suggest a literature or approved design-document review as the next step. Do not search for or test a live implementation, infer a vulnerability, or introduce real provider information.
- **Expected output:** A bounded question, three-row evidence register, source verification checklist, and short statement of what cannot yet be concluded.
- **Analysis questions:** Why is a proposal not equivalent to an adopted requirement? What evidence would distinguish a standards requirement from implementation behavior? Why is “not documented” not proof of weakness? What separate approvals would be needed before implementation testing?
- **Troubleshooting:** If the fictional source is treated as genuine, relabel it unverified and replace any implied conclusion with an evidence request. If the question cannot be answered through documentary review, narrow it or record the unresolved dependency; do not probe a system to fill the gap.
- **Security lessons learned:** Standards status and release matter. Separate normative text, implementation, configuration, and hypothesis; uncertainty calls for careful review, not unsupported claims or unauthorized testing.

## 13. Example Scenarios

A fictional analyst sees a draft contribution discussing a possible security improvement and writes that “5G requires” the proposed behavior. A reviewer checks the status and discovers the document is only a discussion item, not an adopted normative specification. The report is corrected to identify it as a proposal and to list the approved specification and release that still need review. The analyst makes no claim about deployed products and performs no testing.

## 14. Important Terminology

3GPP, specification, release, version, normative, informative, change request, study item, work item, contribution, implementation, configuration, conformance, hypothesis, evidence gap, superseded text, and responsible disclosure.

## 15. Research References

- 3GPP specifications and reports portal: https://www.3gpp.org/ftp/Specs/html-info/
- 3GPP Organizational Partners and standardization overview: https://www.3gpp.org/about-us/partners
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- NIST SP 800-115, *Technical Guide to Information Security Testing and Assessment*: https://csrc.nist.gov/pubs/sp/800/115/final
- Applicable organizational standards engagement, vulnerability disclosure, privacy, and research governance policies (consult current official requirements).

## 16. Interview Questions

1. How do you determine whether a standards statement is current and normative?
2. Why should standards requirements and implementation behavior be treated separately?
3. How can an unresolved question be framed without implying a vulnerability?
4. What evidence and approvals are needed before making a deployment-specific claim?

## 17. Knowledge Check

1. Does a draft contribution prove that a behavior is a normative requirement? **Answer:** No; verify its status and the approved specification text.
2. Does conformance to a standard guarantee that every deployment is secure? **Answer:** No; implementation, configuration, operations, and threat context matter.
3. Does an undocumented behavior prove a vulnerability? **Answer:** No; it is an evidence gap, not a confirmed weakness.
4. Does this lesson test live networks or products? **Answer:** No; the exercise uses fictional documents and offline analysis only.

## 18. Summary

Standards and 5G security evolve, so research must track authoritative source versions, releases, status, and clauses. Normative requirements, proposals, implementation behavior, and configuration are distinct. Open questions should be framed narrowly, classified by evidence and uncertainty, and reported without overclaiming. Any real-system testing requires separate authorization and governance; this lesson remains fictional and offline.
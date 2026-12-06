# Lesson 03: 5G Security Research Methods and Reproducibility

## 1. Learning Objectives

Learners will formulate a bounded and answerable security research question, distinguish observation from inference, design a reproducible offline study using synthetic inputs, document assumptions and deviations, assess validity and uncertainty, and report findings responsibly without overgeneralizing to live networks or subscribers.

## 2. Introduction

Security research is useful when its question, method, evidence, and limitations can be examined by others. A repeatable procedure does not automatically produce a correct result, and a result from a small simulated example does not establish how a deployed 5G system behaves. Telecom research also needs careful authorization, privacy, and service-continuity controls. This lesson uses a fictional paper exercise only: no live network interaction, subscriber data, vulnerability testing, or traffic generation is required or authorized.

## 3. Technical Explanation

Begin with a research question that specifies the property being examined, the context and version, the evidence needed, and what decision the result may inform. Keep the scope narrow enough that the method can answer it. Separate hypotheses from observations and interpretations. Define terms, units, time basis, inclusion criteria, exclusions, and success or stop conditions in advance. A hypothesis is not evidence; negative results are bounded by the test’s coverage and sensitivity.

A reproducibility package should identify the study version, author role, question, authorization and scope, fixture provenance, schema, procedure, expected observations, environment or tool versions if applicable, configuration, analysis rules, deviations, and cleanup. For an offline exercise, a manifest and fixed fictional worksheet can be enough. Preserve input fixtures and distinguish derived artifacts. Where software is used in a separately approved environment, document dependencies and deterministic settings, avoid secrets in logs, and retain only approved minimal artifacts. Hashes can help identify unchanged files but do not validate their safety, provenance, or truth.

Evaluate validity at several levels. Construct validity asks whether the measure represents the concept. Internal validity asks whether the observed difference can be attributed to the tested factor rather than confounders. External validity asks whether findings apply beyond the modeled conditions. Reliability asks whether the procedure yields consistent observations under stated conditions. Threats include ambiguous event labels, missing data, biased samples, changes in configuration, uncontrolled versions, observer expectations, and measurement error. Triangulation or independent review can help, but does not erase limitations.

Responsible reporting states what was tested, where, when, under which authorized scope, with what data, and what remains unknown. Minimize disclosure of sensitive implementation details and coordinate responsibly when findings could affect a vendor or operator. Never publish personal data, secrets, exploitable access details, or information outside the authorization. Avoid sensational language and claims that generation labels, a simulator, or one test prove security or insecurity.

## 4. Internal Working

The study lead writes a purpose and bounded question, then obtains appropriate review of scope, privacy, safety, and authorization. The researcher specifies the method, synthetic fixture version, evaluation criteria, and stop conditions before examining outcomes. A peer checks whether the method can answer the question and whether input values are clearly fictional. The researcher records observations separately from interpretations, records deviations rather than silently changing the method, and retains only approved artifacts. A reviewer challenges alternative explanations, validity threats, and unsupported generalizations. The final report includes a reproducibility manifest and limitations. Any proposal to use real systems or data is routed through a separate authorization and governance process and is not part of this lesson.

## 5. Architecture Diagram

```mermaid
flowchart LR
  Q[Bounded research question] --> SCOPE[Authorization, exclusions, stop conditions]
  SCOPE --> DESIGN[Predefined method and evaluation criteria]
  SYN[Clearly fictional fixture] --> DESIGN
  DESIGN --> RUN[Offline paper analysis]
  RUN --> OBS[Record observations and deviations]
  OBS --> REVIEW[Peer review, validity and uncertainty]
  REVIEW --> REPORT[Scoped report with reproducibility manifest]
  REPORT --> CLEAN[Controlled artifact handling and cleanup]
  REAL[Live systems or subscriber data] -. not used in this lesson .-> SCOPE
```

## 6. Protocols Involved

Research examples may refer conceptually to 5GS architecture and procedures in 3GPP TS 23.501 and TS 23.502, or security requirements in TS 33.501. Specifications evolve and deployments differ; cite the exact release and clause when making a standards-related claim. A fictional event table or state diagram is not a protocol trace and does not demonstrate conformance. This lesson generates no protocol messages, traffic, or live measurements.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No UE, SIM, RAN, core network, radio, SDR, server, or network connection is required. Do not radiate or connect to a public or operational network as part of this exercise.

## 8. Software and Tools

Use a document editor or spreadsheet to complete the fictional protocol-neutral worksheet and manifest. No scanner, packet analyzer, simulator, repository hosting, external service, or software installation is needed. A separate authorized study may require reviewed tools and containment, but that is outside this lesson. Do not upload course artifacts or include credentials, personal information, or provider-specific operational details.

## 9. Real-World Applications

Clear research methods help teams evaluate defensive controls, compare documented configurations, test educational hypotheses, and communicate uncertainty. Reproducible records make peer review and follow-up more efficient. Carefully bounded findings can inform standards discussion and engineering priorities, provided researchers distinguish a modeled result from a deployment-specific observation and coordinate sensitive disclosures appropriately.

## 10. Security Risks

Poorly scoped studies can drift into unauthorized testing, service disruption, or collection of personal information. Reports and artifacts can expose credentials, subscriber data, topology, or exploitable details. Confirmation bias, selective reporting, ambiguous metrics, and unrecorded changes can create false assurance or false alarms. A repeatable result may still be invalid because the measure is wrong or conditions are unrealistic. A simulator can encode assumptions that omit important deployment behavior. Findings may be misrepresented as proof that all networks of a generation or vendor are secure or vulnerable.

## 11. Detection and Defense

Require a documented question, owner, authorization, scope, exclusions, data plan, and stop conditions before work begins. Prefer synthetic, minimized, offline inputs. Predefine measures and decision criteria; preserve input versions and record changes, environment, assumptions, and deviations. Separate raw observations, analysis, and interpretation. Use independent review and consider alternative explanations, missingness, bias, construct validity, and generalizability. Label uncertainty and negative-result limits. Review reports and artifacts for personal data, secrets, sensitive topology, and unsafe operational detail; apply approved retention and responsible disclosure procedures. Stop and seek review if a proposed method exceeds the written scope or introduces real data or external systems.

## 12. Practical Lab

**Objective:** Create a compact research protocol and reproducibility record for a fictional, offline study, then identify validity threats and limits on its conclusions.

- **Required hardware:** Paper worksheet or offline computer only; no telecom or network hardware.
- **Required software:** Text editor or spreadsheet; no simulator, scanner, packet tool, or online repository.
- **Architecture:** Follow bounded question → synthetic fixture → predefined method → recorded observation → independent review → limited report in Section 5.
- **Setup requirements:** Use fictional case `RESEARCH-DEMO-01`. The entire dataset is this invented table: `fixture=v1 | condition=CONTROL-DEMO | expected_label=ALLOW-DEMO | observed_label=ALLOW-DEMO`; `fixture=v1 | condition=CONTROL-DEMO | expected_label=DENY-DEMO | observed_label=DENY-DEMO`; `fixture=v1 | condition=EDGE-DEMO | expected_label=REVIEW-DEMO | observed_label=UNKNOWN-DEMO`. These are pedagogical labels, not network events, actual control outcomes, or claims about a product. No real identifiers, measurements, configurations, or incident records are used.
- **Safe instructions:** On paper, write one narrow question that can be answered from the table; define what `expected`, `observed`, and `unknown` mean and state that labels are invented. Record fixture version, date, researcher role, scope, method, decision criteria, and stop conditions in a brief manifest. Summarize the three rows without converting `UNKNOWN-DEMO` to pass or fail. Write one observation and one separate interpretation. Identify at least two validity threats (for example, tiny constructed sample and labels that may not represent a real security property) and specify what conclusions cannot be drawn. Ask a peer to review whether the question is answerable and the report overclaims. Do not run tools, access systems, infer live network behavior, or add records from real sources.
- **Expected output:** A one-page protocol/manifest, a concise observation and interpretation, a peer-review note, and explicit limitations.
- **Analysis questions:** Does an expected/observed match establish control effectiveness? How does the unknown case affect interpretation? Which validity threats prevent generalization? What extra authorization and review would be needed before any real-world study?
- **Troubleshooting:** If the question cannot be answered by the fictional table, narrow or revise it before analysis and record the revision. If a learner treats an unknown as a definitive result, preserve it as unknown. If real data, a live system, or unapproved method is proposed, stop and keep the exercise offline.
- **Security lessons learned:** Reproducibility makes methods inspectable, not automatically valid. Bound the claim to the evidence, document uncertainty, and keep authorization and safe handling central.

## 13. Example Scenarios

A fictional team reports that a worksheet’s three expected and observed labels align for two cases and remain unknown for a third. A reviewer notes that the labels are invented, the sample is tiny, and no deployment conditions are represented. The team reports only that the paper procedure handled the supplied fixture as specified; it does not claim that a 5G product or network is secure. The manifest preserves the fixture version and the unknown outcome.

## 14. Important Terminology

Research question, hypothesis, observation, inference, reproducibility, repeatability, construct validity, internal validity, external validity, reliability, confounder, inclusion criteria, deviation, uncertainty, negative result, responsible disclosure, and generalizability.

## 15. Research References

- NIST SP 800-115, *Technical Guide to Information Security Testing and Assessment*: https://csrc.nist.gov/pubs/sp/800/115/final
- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*: https://csrc.nist.gov/pubs/sp/800/86/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- Applicable organizational research ethics, security testing, data governance, and vulnerability disclosure policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. What belongs in a reproducibility manifest for a security study?
2. How do repeatability and validity differ?
3. How would you report an unknown or negative result without overstating it?
4. What validity threats limit conclusions from a small synthetic exercise?

## 17. Knowledge Check

1. Does a repeatable result prove that the method measures the intended security property? **Answer:** No; repeatability does not establish construct validity.
2. Can a tiny synthetic exercise establish the security of deployed 5G networks? **Answer:** No; the result is limited to its fictional inputs and stated method.
3. Should an unknown observation be silently treated as success or failure? **Answer:** No; preserve and explain the unknown.
4. Does this lab authorize live testing or use of subscriber data? **Answer:** No; it is a fictional offline worksheet exercise only.

## 18. Summary

Responsible 5G security research uses a narrow question, documented authorization and scope, predefined methods, synthetic or minimized inputs, preserved versions, and transparent reporting. Reproducibility supports scrutiny but does not prove correctness, validity, representativeness, or deployment security. Separate observations from interpretation, retain uncertainty, limit claims to evidence, and stop when scope or data boundaries become unclear. This lesson uses only a fictional offline worksheet.
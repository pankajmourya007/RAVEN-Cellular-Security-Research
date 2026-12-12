# 5G-RAVEN Research Methodology

This document defines how 5G-RAVEN lessons research, classify and report telecom security claims. It is a documentation standard for the course: it governs how a finding is written so that a second researcher can check it. It does not authorize testing of any system.

## 1. Authorization and scope come first

No research activity described in this course assumes access to live telecom infrastructure. Assessment work requires, before any evidence is interpreted:

- a written objective stating the security property under evaluation;
- a defined scope: systems, functions, data classes and interfaces in bounds;
- explicit exclusions (for example: no radio transmission, no production credentials, no subscriber records, no public operator systems);
- rules of engagement covering permitted evidence, data minimization, communications, stop conditions and the approval period;
- a named sponsor contact and an escalation path for service-continuity concerns.

Conceptual understanding of an attack surface is not permission to test it. A lesson that analyzes a fictional or published system must say so, and must not present paper analysis as implementation evidence.

## 2. State the property before collecting evidence

Every research question is written as a checkable property before evidence is gathered. A usable property names the procedure, the decision maker, the cohort and the expected outcome. Example form: "Every successful initial registration in the supplied fresh-authentication cohort has a corresponding completed security-context establishment." Cohort definitions must state exclusions (for example, context reuse) so that the denominator of the claim is reproducible.

## 3. Classify every claim by evidence grade

Each substantive claim carries one of the following grades. The grade travels with the claim into summaries, tables and reports; it is not dropped when a finding is paraphrased.

| Grade | Meaning | Minimum support |
| --- | --- | --- |
| Confirmed vulnerability | A weakness in an identified product, version or configuration, established by vendor, CVE record, or authorized assessment evidence | CVE record and/or vendor advisory, or scoped assessment evidence with versions recorded |
| Vendor-reported vulnerability | Disclosed by the vendor, possibly without public reproduction | Vendor advisory with affected versions and patch status |
| Academically demonstrated | Shown in peer-reviewed or formally reviewed research under stated model assumptions | Publication with model, assumptions and scope recorded |
| Independently reproduced | Reproduced by a party independent of the original reporter | Reproduction record with environment and version |
| Potential weakness | A design or configuration concern that evidence suggests but does not confirm | Documented analysis; explicitly labeled potential |
| Theoretical attack | A plausible attack path derived from specification analysis, not demonstrated against an implementation | Specification clauses cited; labeled theoretical |
| Unverified claim | Reported without checkable evidence | Labeled unverified; never used as a premise for further claims |

A formal-analysis result is graded against its model and specification release. Applying it to a later release requires comparing model assumptions and specification changes. A product-level claim additionally requires product evidence.

## 4. Separate the four recurring decisions

Many incorrect telecom findings result from collapsing distinct decisions. Research records keep these separate:

1. **Discovery** — a service or profile was located (for example, an NRF discovery response).
2. **Transport authentication** — peers were authenticated (for example, certificate validation under the configured profile).
3. **Operation authorization** — the producer permitted the specific operation.
4. **Service outcome** — the underlying service decision (registration acceptance, session establishment, packet forwarding) actually occurred.

Evidence for one decision is not evidence for another. A successful discovery response does not establish authorization; a registration record does not establish forwarding; an N2 transport acknowledgment does not establish a NAS outcome.

## 5. Record correlation honestly

Cross-function conclusions depend on correlation across records. Every correlated claim states:

- the correlation keys used (procedure references, timestamps, identifiers);
- the provenance of each record (which function produced it, export interval, completeness);
- known gaps (missing exports, clock skew, identifier reuse).

If an export interval is unavailable or a record class is absent, the affected outcome is recorded as unknown. Absence of evidence is never reported as evidence of a specific failure mode.

## 6. Documentation attack surfaces, not attack steps

Lessons describe attack surfaces at the level needed for defensive evaluation: affected component and interface, trust assumptions, prerequisites in non-operational terms, potential impact, detection indicators and mitigations. For restricted techniques (identity exposure, signaling abuse, rogue-infrastructure threat models), the course covers architecture, threat models, published findings, prerequisites at a non-operational level, detection and defensive controls. It does not provide operational instructions for misuse, and it does not treat a threat-model entry as evidence of exploitability.

## 7. Vulnerability documentation standard

A vulnerability record in this course states: identifier (CVE where one genuinely exists), affected product or component, affected versions, root cause, prerequisites, attack surface, potential impact, severity basis, exploitability evidence class, vendor response, patch status, mitigation and original references. Where any field is unknown, it is recorded as unknown. Inventing a CVE identifier, affected version, patch or exploit status is a course defect.

## 8. Synthetic data rules

Worked examples use fictional operators, synthetic subscriber identities, reserved-domain identifiers (for example, `*.invalid`) and offline or paper-only records. Synthetic material trains method; it is not evidence about any real network and must be labeled as synthetic where it appears. No lesson uses real subscriber identities, real credentials or real operator-internal data.

## 9. Verification checklist for each lesson

Before a lesson is marked complete in COURSE-ROADMAP.md, verify:

- technical accuracy against the cited specification versions and clauses;
- correct 3GPP terminology, with abbreviations defined at first use;
- Mermaid diagrams render (valid syntax, labeled boundaries);
- every reference resolves to a real document at the stated version;
- claim grades are present and consistent (no theoretical attack relabeled as a vulnerability);
- no duplicated content with earlier lessons beyond deliberate cross-reference;
- all 19 lesson sections present;
- professional technical English throughout;
- safety boundaries stated (no operational misuse instructions).

## 10. Reporting discipline

Reports and lesson summaries state: objective, scope and exclusions, evidence considered, observations, interpretation against the stated property, impact limited to what the evidence supports, limitations and coverage gaps, and remediation guidance. An impact that was not validated is described as unvalidated. Retesting claims require fresh evidence under the original scope; a closed ticket is not evidence.

## Sources

- 3GPP TS 33.501 (security architecture and procedures) and TS 23.501 (system architecture), Release 17 pinned versions recorded in REFERENCES.md.
- NIST SP 800-115, *Technical Guide to Information Security Testing and Assessment* (2008) — general testing guidance, not 5G-specific normative guidance.
- CVE Program, CWE and CVSS v4.0 documentation for vulnerability-record fields (see REFERENCES.md).

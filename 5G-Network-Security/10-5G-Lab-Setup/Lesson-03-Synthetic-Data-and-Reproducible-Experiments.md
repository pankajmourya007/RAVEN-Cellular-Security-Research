# Lesson 03: Synthetic Data and Reproducible Experiments

## 1. Learning Objectives

Learners will explain how synthetic data reduces privacy and operational risk, design clearly fictional telecom-like records that cannot be mistaken for real subscriber data, document experiment inputs and conditions, distinguish repeatability from proof of correctness, and produce a minimal reproducibility manifest for an offline exercise.

## 2. Introduction

Training data should teach the intended concept without exposing real people, credentials, networks, or provider operations. Synthetic records are deliberately fabricated and should be labeled as such at creation, storage, and export. Reproducibility means another learner can understand the inputs, assumptions, steps, and expected observations well enough to repeat the exercise; it does not mean a result is correct, standards-conformant, or representative of production. This lesson uses paper-based examples and does not require code, a simulator, or network access.

## 3. Technical Explanation

Synthetic data can include mock identifiers, event times, procedure labels, configuration values, packet summaries, and logs. Values should be purpose-built, obviously fictional, and documented as non-routable/non-operational where applicable. Avoid deriving samples from real subscriber records by simple masking: quasi-identifiers, rare event patterns, timestamps, location fields, and stable pseudonyms can remain linkable. Do not copy production data into a training environment, even if names are removed. A synthetic dataset should not contain valid credentials, keys, real phone numbers, real subscriber identifiers, provider addresses, or actual personal or location data.

A dataset manifest records its title and version, creation date, author/owner role, intended learning objective, synthetic provenance, schema, field definitions, units/timezone, constraints, known omissions, and permitted use. Where generated programmatically in an approved later exercise, record generator version and configuration, and a deterministic seed if it is safe to disclose. Never use a production secret or sensitive seed. A fixed seed can make output repeatable, but it does not make the generator unbiased, secure, or realistic.

An experiment record should capture the question, scope and authorization, dataset/version, environment and tool versions, configuration, procedure, expected outputs, observed outputs, deviations, and cleanup. Keep original input fixtures immutable; label derived or transformed results and record the transformation. Compare like with like: changed data, software versions, time settings, or configuration may explain differing outcomes. Reproducibility is improved by versioned schemas, stable filenames, explicit assumptions, documented units, and small test fixtures with known expected results. Avoid claiming results generalize beyond the modeled conditions.

## 4. Internal Working

The instructor defines the learning question and minimum fields needed. A dataset author creates fictional values from scratch, assigns unmistakable `DEMO` labels, reviews them for realistic identifiers or sensitive content, and documents schema, assumptions, limitations, and version. The lab owner approves storage and permitted use. Learners record the exact fixture version, procedure, tool/environment versions if used, and observations; they do not overwrite the source fixture. A reviewer checks that records are synthetic, outputs are interpretable, and conclusions match the exercise scope. Updates create a new dataset or experiment version with a change note. At completion, temporary outputs are retained or deleted according to the exercise plan.

## 5. Architecture Diagram

```mermaid
flowchart LR
  OBJ[Learning question and approved scope] --> SPEC[Minimal schema and fictional constraints]
  SPEC --> GEN[Create synthetic fixture]
  GEN --> REVIEW[Review for real identifiers / secrets]
  REVIEW -->|approved| MAN[Versioned manifest and immutable input]
  REVIEW -->|problem found| REVISE[Replace values; review again]
  MAN --> RUN[Offline or explicitly contained experiment]
  RUN --> LOG[Record versions, settings, steps, observations]
  LOG --> COMP[Compare expected and observed results]
  COMP --> LIMIT[Document deviations and limitations]
  LIMIT --> OUT[Versioned, minimized output and cleanup]
```

## 6. Protocols Involved

Synthetic exercises may model 5GS registration, NAS/NGAP event labels, PDU session state, PFCP, GTP-U summaries, IMS/SIP records, charging fields, or generic IP flows. A fixture is not a protocol trace unless it was deliberately constructed as one and reviewed against the relevant specification and release. A schema field named after a protocol element does not guarantee its semantics are correct. This lesson generates no traffic; learners describe modeled fields and state assumptions rather than treating mock records as live observations.

## 7. Hardware Involved

Paper or an offline computer is sufficient. No radio, SIM, UE, RAN, core hardware, or network connection is required. If a separate authorized course exercise later uses a simulator, apply the isolation and preflight controls in Lesson 01, and document the environment without placing production data or secrets in images, snapshots, or logs.

## 8. Software and Tools

Use a document editor or spreadsheet to write a manifest and experiment log. No generator, database, packet analyzer, cloud service, or external upload is needed. A future approved coding exercise may use version control and a local deterministic generator, but must document dependencies and avoid real personal data or secrets. Do not use production exports, scraped data, public subscriber datasets, real identifiers, or external services to create or enrich the fixture.

## 9. Real-World Applications

Synthetic data supports education, software testing, demonstrations, documentation, and reproducible security exercises while limiting exposure of subscriber and provider information. Versioned fixtures help reviewers reproduce an issue and compare behavior across controlled releases. They are especially valuable where real data is unnecessary or disclosure is prohibited, but should not be used to make unsupported claims about field performance or deployment security.

## 10. Security Risks

Risks include accidental reuse of real data, weak anonymization, valid-looking identifiers that route or resolve, embedded secrets, unintended personal data in timestamps or location fields, dataset poisoning, undocumented generator changes, nondeterministic behavior, and overconfidence in synthetic results. A fixed seed or hash does not establish that a dataset is safe, unbiased, or accurate. Logs, screenshots, and derived exports can reintroduce sensitive information. Fixtures that mimic real provider configurations too closely may disclose topology or operational details.

## 11. Detection and Defense

Create data from scratch using obviously fictional labels and reserved/demo values; avoid real-world identifiers, keys, addresses, and locations. Keep schemas minimal and include a synthetic-data banner in files and outputs. Review fixtures and derived artifacts for personal data, credentials, and provider-specific details before sharing. Version datasets and generators, document all assumptions and transformations, preserve source fixtures, and use access-controlled storage. Record tool and environment versions, time basis, configuration, and deviations. Test repeatability with a small known example, but state what the test does not validate. Never interpret reproducibility as proof of production representativeness or security.

## 12. Practical Lab

**Objective:** Produce a manifest and run record for a tiny fictional 5G registration-event dataset, and identify what would be required to reproduce the analysis.

- **Required hardware:** Paper worksheet or offline computer; no network hardware.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Follow the synthetic fixture → review → manifest → offline analysis → documented output flow in Section 5.
- **Setup requirements:** Use only invented case `DATA-DEMO-01` and labels such as `UE-DEMO-A`, `AMF-DEMO-A`, and `EVENT-DEMO-01`. Use fictional UTC times and event names; do not copy, hash, mask, or derive records from real data.
- **Safe instructions:** Create a three-row table with columns `fixture_version`, `event_id`, `event_time_utc`, `source_role`, and `event_label`. Use invented values such as `v1`, `EVENT-DEMO-01`, `10:00:00Z`, `AMF-DEMO-A`, and `registration-start`; make two additional rows with clearly fictional values. Add a manifest with objective, synthetic provenance, schema definitions, units/time basis, author role, version, assumptions, and known limitations. Write a run log with the analysis question, exact fixture version, steps, expected observation, observed observation, deviations, reviewer, and cleanup. Check that no value resembles a real credential, subscriber identity, phone number, routable address, or location. Do not run network software, use real records, or attempt to resolve any identifier.
- **Expected output:** A tiny synthetic fixture, dataset manifest, reproducibility run log, and short statement of limitations.
- **Analysis questions:** Which fields are necessary for the learning question? What information would another learner need to repeat the analysis? Does the fixed example demonstrate production behavior? What risks remain even when every row is labeled synthetic?
- **Troubleshooting:** If a value could be mistaken for a real identifier or an assumption is undocumented, replace or remove it and increment the fixture version; do not attempt to validate it against a real system.
- **Security lessons learned:** Synthetic data must be visibly fictional and reviewed; reproducibility depends on documented inputs and conditions, and does not establish correctness or real-world validity.

## 13. Example Scenarios

A fictional class compares two versions of an event-labeling worksheet. The author changes the schema description but leaves the fixture version unchanged, so learners obtain inconsistent interpretations. The reviewer stops distribution, assigns a new version, records the schema change, and updates the expected observations. The class repeats its paper analysis using the new manifest and documents the result as valid only for the fictional fixture—not as evidence about a deployed network.

## 14. Important Terminology

Synthetic data, fixture, manifest, schema, provenance, deterministic seed, versioning, reproducibility, repeatability, immutable input, transformation, expected result, observed result, deviation, assumption, and representativeness.

## 15. Research References

- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response* (documentation and reproducibility principles): https://csrc.nist.gov/pubs/sp/800/86/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- Applicable organizational data-classification, privacy, software-testing, and retention policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. What is the difference between synthetic data and anonymized production data?
2. Which fields and environment details belong in a reproducibility manifest?
3. Why does a deterministic seed not prove a result is valid or unbiased?
4. How should a changed schema or generator be reflected in dataset versioning?

## 17. Knowledge Check

1. Is removing names from real subscriber records enough to make them safe for training? **Answer:** No; quasi-identifiers and event patterns can remain linkable.
2. Does repeating the same synthetic experiment prove production behavior? **Answer:** No; it demonstrates repeatability only under documented modeled conditions.
3. Should experiment outputs overwrite the original fixture? **Answer:** No; preserve inputs and identify derived outputs separately.
4. Does this lab require real subscriber data, network connectivity, or a simulator? **Answer:** No; it is a fabricated offline worksheet exercise.

## 18. Summary

Safe, reproducible exercises use purpose-built fictional fixtures, minimal schemas, explicit manifests, versioned inputs, and documented run conditions. Review data for realistic identifiers and secrets, preserve source fixtures, and record assumptions and deviations. Repeatability improves learning and review, but cannot prove correctness, privacy, representativeness, or production security. This lesson's exercise is offline and uses no real telecom data.
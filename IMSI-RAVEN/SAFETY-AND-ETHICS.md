# Safety and Ethics Policy - IMSI-RAVEN

> **Status:** This is an educational policy document, not legal advice. Jurisdiction-specific law is for qualified counsel.

## 1. Purpose

This document states the boundaries that govern every lesson, exercise, and example in IMSI-RAVEN: a research-oriented educational course on IMSI-catcher technology, cellular threat analysis, and detection. It defines what the course teaches, what it never teaches, and how the learner should handle the material.

## 2. Scope of the Course

Permitted and taught:

- Reading and analysing 3GPP/ETSI/O-RAN specifications and published research.
- Threat modelling, evidence grading, register-based analysis, and defensive methodology.
- Receive-only observation and offline sample analysis in authorised settings.
- Analysis of records and captures that are synthetic or obtained under proper authorisation.
- Privacy impact assessment, forensic evidence discipline, and professional reporting.

Never taught or provided:

- Operating or deploying an IMSI catcher, rogue base station, or any transmitting device against real networks.
- Intercepting private communications or content acquisition of any kind.
- Subscriber tracking, identity harvesting, or targeting of any person.
- Instructions, parameters, tooling, or configuration for interference, downgrade inducement, or network access.

## 3. Risk-Posture Classes (from Module 07 Lesson 03)

| Class | Activity | Course posture |
| --- | --- | --- |
| L-A | Receive-only passive observation, authorised | Taught with provenance discipline |
| L-B | Offline analysis of saved/synthetic samples | Taught - central to the course |
| L-C | Isolated shielded laboratory work under written institutional and spectrum authorisation (test licences, enclosures, test subscriptions) | Referenced as the only lawful professional venue; not taught operationally here |
| L-D | Interaction with public networks (transmission, impersonation, interference, interception) | Prohibited - the course provides nothing for it |

## 4. Legal Concepts (jurisdiction-generic)

Cellular spectrum is licensed; unauthorised transmission and harmful interference are generally unlawful; interception of communications content is generally prohibited absent statutory authority; equipment regulation and data-protection law apply to devices and data; experimental/test licences and institutional approvals are the lawful routes for laboratory work. Learners must consult their own regulator and institution.

## 5. Ethical Principles

- **Subscriber privacy first:** all examples use fictional operators and synthetic identities.
- **Proportionality and least capability:** use the minimum sufficient method and data.
- **Honest uncertainty:** evidence grades and non-conclusions are mandatory companions to every claim.
- **Non-maleficence:** no content that lowers the cost of harmful action, in any generation or framing.
- **Accountability:** provenance, authorisation, and retention are documented.
- **Reciprocity:** the course grades its own claims with the same instruments it applies to others.

## 6. Data Handling

Samples, records, and logs are handled as sensitive personal data where applicable: purpose limitation, minimisation, retention schedules, access control, aggregation thresholds, and hashed custody records. Synthetic datasets are labelled; no real subscriber data is used in this course's exercises.

## 7. Refusal Protocol

If a request asks for operational detail (transmission, impersonation, interception, interference, targeting, deployment), the response is: decline the operational part, restate the educational boundary, and offer the defensive alternative (threat model, register analysis, detection design, audit question). The course demonstrates this pattern in its lessons.

## 8. Reporting and Responsible Disclosure

If a learner discovers a real vulnerability in an operator system or product during authorised research: report through the operator's or vendor's security contact (responsible disclosure), respect coordinated timelines, minimise data, and do not publish details before coordination. This course describes no discovery procedures; the principle applies to authorised work done elsewhere.

## 9. Self-Check Before Any Activity

1. Do I have written authority for this data and this method?
2. Is the data synthetic or authorised - and handled under a retention/access plan?
3. Am I staying receive-only/offline, or is this an authorised isolated laboratory context with documented approvals?
4. Could this output identify or target any person? If so, stop and minimise.
5. Does my claim state its evidence grade, scope, and non-conclusions?

If any answer is uncertain or negative, stop and consult the institution.

## 10. Related Documents

- Course README (scope and structure).
- RESEARCH-METHODOLOGY.md (how claims are graded).
- Module 07 Lesson 03 (RF laboratory safety and legal boundaries).
- Module 11 Lesson 05 (lawful interception vs. security investigation boundaries).
- Module 12 Lesson 01 (authorisation and rules of engagement).

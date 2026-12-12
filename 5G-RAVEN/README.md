# 5G-RAVEN

## 5G Red Team Assessment and Vulnerability Exploration Network

5G-RAVEN is a research-oriented course on 5G security assessment, protocol analysis, vulnerability research, and defensive validation. It teaches how to reason about telecom attack surfaces without turning that knowledge into unauthorized access or service disruption.

## Course purpose

This collection develops knowledge of:

- 5G Standalone (SA), Non-Standalone (NSA), 5G Core, and Radio Access Network (RAN) architecture.
- Trust boundaries among network functions, interfaces, operators, tenants, and management systems.
- NAS, RRC, NGAP, PFCP, GTP-U, HTTP/2, Service-Based Interfaces (SBIs), IMS, SIP, Diameter, and legacy interconnects.
- Subscriber identity protection, 5G authentication, authorization, and security-context establishment.
- Threat modeling, attack-surface mapping, vulnerability research, evidence handling, and professional reporting.
- The difference between a design concern, an academic finding, a product vulnerability, and a confirmed incident.

## Safety and authorization

All lessons are for education and authorized research. Examples use fictional operators, synthetic identities, simulated architectures, offline captures, or published evidence. The course does not provide procedures for tracking subscribers, intercepting communications, deploying rogue cellular infrastructure, accessing operator APIs, disrupting public networks, or exploiting real systems.

Do not transmit radio signals or connect experimental equipment to public or operational networks. A conceptual prerequisite is not permission to test. Any real assessment requires written authorization, a defined scope, rules of engagement, service-continuity safeguards, and applicable legal review.

## How to use this course

1. Follow [COURSE-ROADMAP.md](COURSE-ROADMAP.md) in numerical order.
2. Use the lesson references to locate current 3GPP, ETSI, GSMA, NIST, ENISA, CISA, CVE, and academic sources.
3. Treat the cited release and version as part of every standards claim.
4. Label findings as confirmed, vendor-reported, academically demonstrated, reproduced, potential, theoretical, or unverified.
5. Complete exercises on paper or with offline synthetic material unless a separate authorization explicitly permits another environment.

## Lesson format

Each lesson uses the same structure: objectives, introduction, technical background, internal operation, diagram, protocols and interfaces, security mechanisms, attack-surface analysis, threat model, research status, red-team perspective, defensive controls, a safe exercise, synthetic scenarios, terminology, references, interview questions, knowledge check, and summary.

## Relationship to existing material

The workspace contains an earlier `5G-Network-Security` course with broad introductory, protocol, identity, forensics, hardware, defensive, and advanced-research coverage. This collection is a separate, more structured red-team research textbook. It preserves the earlier course and adds explicit trust-boundary analysis, assessment methodology, evidence grading, vulnerability-intelligence workflows, and public case studies.

## Status

Complete. The collection contains 79 lessons across 15 modules, plus the glossary, reference baseline, research methodology, attack-surface map, and roadmap. The roadmap records completion by module and batch.
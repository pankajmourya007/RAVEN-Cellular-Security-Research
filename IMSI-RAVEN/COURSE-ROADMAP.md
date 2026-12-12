# Course Roadmap and Progress Checklist - IMSI-RAVEN

> **Status: COMPLETE** - all 83 lessons across Modules 01-15 and the foundation documents exist and are verified. Batch logs were removed by request; this checklist is the authoritative list.

## Learning progression

1. **Modules 01-02:** normal operation first - generations, architecture, trust boundaries, subscriber identity.
2. **Module 04:** authentication, key agreement and ciphering per generation.
3. **Modules 03, 05, 08:** IMSI catchers, rogue base stations, and evidence-graded attack-surface research.
4. **Modules 06-07:** protocol security and receive-only/offline SDR research.
5. **Modules 09-11:** privacy threat models, detection science, and forensics.
6. **Modules 12-15:** assessment methodology, tooling, advanced 5G, and research case studies.

## Foundation documents

- [x] ATTACK-SURFACE-MAP
- [x] GLOSSARY
- [x] INDEX
- [x] README
- [x] REFERENCES
- [x] RESEARCH-METHODOLOGY
- [x] SAFETY-AND-ETHICS

## Module 01 - Cellular Network Fundamentals

- [x] Lesson 01 Why Cellular Networks Expose Identity (`01-Cellular-Network-Fundamentals/Lesson-01-Why-Cellular-Networks-Expose-Identity.md`)
- [x] Lesson 02 From GSM to 5G RAN and Core Evolution (`01-Cellular-Network-Fundamentals/Lesson-02-From-GSM-to-5G-RAN-and-Core-Evolution.md`)
- [x] Lesson 03 The Radio Access Network (`01-Cellular-Network-Fundamentals/Lesson-03-The-Radio-Access-Network.md`)
- [x] Lesson 04 The Core Network (`01-Cellular-Network-Fundamentals/Lesson-04-The-Core-Network.md`)
- [x] Lesson 05 Interfaces and Trust Boundaries (`01-Cellular-Network-Fundamentals/Lesson-05-Interfaces-and-Trust-Boundaries.md`)
- [x] Lesson 06 Cell Selection and Broadcast Information (`01-Cellular-Network-Fundamentals/Lesson-06-Cell-Selection-and-Broadcast-Information.md`)
- [x] Lesson 07 Roaming Interworking and Legacy Fallback (`01-Cellular-Network-Fundamentals/Lesson-07-Roaming-Interworking-and-Legacy-Fallback.md`)
- [x] Lesson 08 Architectural Changes 2G to 5G Identity Consequences (`01-Cellular-Network-Fundamentals/Lesson-08-Architectural-Changes-2G-to-5G-Identity-Consequences.md`)

## Module 02 - SIM and Subscriber Identity

- [x] Lesson 01 SIM and USIM Architecture and Security Functions (`02-SIM-and-Subscriber-Identity/Lesson-01-SIM-and-USIM-Architecture-and-Security-Functions.md`)
- [x] Lesson 02 IMSI and IMEI Structure Assignment Transmission (`02-SIM-and-Subscriber-Identity/Lesson-02-IMSI-and-IMEI-Structure-Assignment-Transmission.md`)
- [x] Lesson 03 TMSI and GUTI Temporary Identities and Their Limits (`02-SIM-and-Subscriber-Identity/Lesson-03-TMSI-and-GUTI-Temporary-Identities-and-Their-Limits.md`)
- [x] Lesson 04 SUPI and SUCI 5G Permanent and Concealed Identities (`02-SIM-and-Subscriber-Identity/Lesson-04-SUPI-and-SUCI-5G-Permanent-and-Concealed-Identities.md`)
- [x] Lesson 05 Identity Comparison IMSI IMEI TMSI GUTI SUPI SUCI (`02-SIM-and-Subscriber-Identity/Lesson-05-Identity-Comparison-IMSI-IMEI-TMSI-GUTI-SUPI-SUCI.md`)
- [x] Lesson 06 Identity Allocation Home Networks Privacy Properties (`02-SIM-and-Subscriber-Identity/Lesson-06-Identity-Allocation-Home-Networks-Privacy-Properties.md`)

## Module 03 - IMSI Catcher Fundamentals

- [x] Lesson 01 What Is an IMSI Catcher (`03-IMSI-Catcher-Fundamentals/Lesson-01-What-Is-an-IMSI-Catcher.md`)
- [x] Lesson 02 History and Evolution of IMSI Catchers (`03-IMSI-Catcher-Fundamentals/Lesson-02-History-and-Evolution-of-IMSI-Catchers.md`)
- [x] Lesson 03 IMSI Catcher Architecture Conceptual (`03-IMSI-Catcher-Fundamentals/Lesson-03-IMSI-Catcher-Architecture-Conceptual.md`)
- [x] Lesson 04 How Rogue Base Stations Work Architectural Level (`03-IMSI-Catcher-Fundamentals/Lesson-04-How-Rogue-Base-Stations-Work-Architectural-Level.md`)
- [x] Lesson 05 Legitimate vs Rogue Base Stations (`03-IMSI-Catcher-Fundamentals/Lesson-05-Legitimate-vs-Rogue-Base-Stations.md`)
- [x] Lesson 06 IMSI Catcher Operating Concepts Threat Model Level (`03-IMSI-Catcher-Fundamentals/Lesson-06-IMSI-Catcher-Operating-Concepts-Threat-Model-Level.md`)
- [x] Lesson 07 Cellular Trust Relationships Exploited by Rogue Networks (`03-IMSI-Catcher-Fundamentals/Lesson-07-Cellular-Trust-Relationships-Exploited-by-Rogue-Networks.md`)
- [x] Lesson 08 IMSI Catcher Threat Models and Limitations (`03-IMSI-Catcher-Fundamentals/Lesson-08-IMSI-Catcher-Threat-Models-and-Limitations.md`)

## Module 04 - Cellular Authentication and Encryption

- [x] Lesson 01 GSM Authentication and Ciphering (`04-Cellular-Authentication-and-Encryption/Lesson-01-GSM-Authentication-and-Ciphering.md`)
- [x] Lesson 02 UMTS AKA and Mutual Authentication (`04-Cellular-Authentication-and-Encryption/Lesson-02-UMTS-AKA-and-Mutual-Authentication.md`)
- [x] Lesson 03 LTE EPS AKA and Security Contexts (`04-Cellular-Authentication-and-Encryption/Lesson-03-LTE-EPS-AKA-and-Security-Contexts.md`)
- [x] Lesson 04 5G AKA EAP AKA Prime and Key Hierarchy (`04-Cellular-Authentication-and-Encryption/Lesson-04-5G-AKA-EAP-AKA-Prime-and-Key-Hierarchy.md`)
- [x] Lesson 05 Authentication Vectors Failure Handling and Downgrade Risks (`04-Cellular-Authentication-and-Encryption/Lesson-05-Authentication-Vectors-Failure-Handling-and-Downgrade-Risks.md`)
- [x] Lesson 06 Ciphering Integrity and Security Mode Procedures Compared (`04-Cellular-Authentication-and-Encryption/Lesson-06-Ciphering-Integrity-and-Security-Mode-Procedures-Compared.md`)

## Module 05 - Rogue Base Station Security

- [x] Lesson 01 Rogue and False Base Station Concepts (`05-Rogue-Base-Station-Security/Lesson-01-Rogue-and-False-Base-Station-Concepts.md`)
- [x] Lesson 02 Network Impersonation Threat Models (`05-Rogue-Base-Station-Security/Lesson-02-Network-Impersonation-Threat-Models.md`)
- [x] Lesson 03 Authentication Downgrade Threat Model and Evidence (`05-Rogue-Base-Station-Security/Lesson-03-Authentication-Downgrade-Threat-Model-and-Evidence.md`)
- [x] Lesson 04 Broadcast Information and Network Selection Manipulation Concepts (`05-Rogue-Base-Station-Security/Lesson-04-Broadcast-Information-and-Network-Selection-Manipulation-Concepts.md`)
- [x] Lesson 05 RAN Security Legacy Dependencies and 2G Fallback Risks (`05-Rogue-Base-Station-Security/Lesson-05-RAN-Security-Legacy-Dependencies-and-2G-Fallback-Risks.md`)
- [x] Lesson 06 LTE Limitations and 5G Improvements Evidence Graded Comparison (`05-Rogue-Base-Station-Security/Lesson-06-LTE-Limitations-and-5G-Improvements-Evidence-Graded-Comparison.md`)

## Module 06 - Cellular Protocol Security

- [x] Lesson 01 GSM UMTS Radio and Signalling Protocols (`06-Cellular-Protocol-Security/Lesson-01-GSM-UMTS-Radio-and-Signalling-Protocols.md`)
- [x] Lesson 02 LTE NAS and RRC Security (`06-Cellular-Protocol-Security/Lesson-02-LTE-NAS-and-RRC-Security.md`)
- [x] Lesson 03 5G NAS and RRC Security (`06-Cellular-Protocol-Security/Lesson-03-5G-NAS-and-RRC-Security.md`)
- [x] Lesson 04 Core Transport NGAP GTP U PFCP SCTP (`06-Cellular-Protocol-Security/Lesson-04-Core-Transport-NGAP-GTP-U-PFCP-SCTP.md`)
- [x] Lesson 05 Interworking and IMS Diameter SIP HTTP2 SBI TLS DNS (`06-Cellular-Protocol-Security/Lesson-05-Interworking-and-IMS-Diameter-SIP-HTTP2-SBI-TLS-DNS.md`)
- [x] Lesson 06 Evaluating Protocol Security from Specifications and Offline Analysis (`06-Cellular-Protocol-Security/Lesson-06-Evaluating-Protocol-Security-from-Specifications-and-Offline-Analysis.md`)

## Module 07 - Software Defined Radio and RF Research

- [x] Lesson 01 SDR Fundamentals Spectrum Sampling Modulation IQ (`07-Software-Defined-Radio-and-RF-Research/Lesson-01-SDR-Fundamentals-Spectrum-Sampling-Modulation-IQ.md`)
- [x] Lesson 02 SDR Hardware for Legitimate Research (`07-Software-Defined-Radio-and-RF-Research/Lesson-02-SDR-Hardware-for-Legitimate-Research.md`)
- [x] Lesson 02B Receive Only Observation and Offline Sample Analysis (`07-Software-Defined-Radio-and-RF-Research/Lesson-02B-Receive-Only-Observation-and-Offline-Sample-Analysis.md`)
- [x] Lesson 03 RF Laboratory Safety and Legal Boundaries (`07-Software-Defined-Radio-and-RF-Research/Lesson-03-RF-Laboratory-Safety-and-Legal-Boundaries.md`)

## Module 08 - IMSI Catcher Attack Surface Research

- [x] Lesson 01 Identity and Privacy Techniques (`08-IMSI-Catcher-Attack-Surface-Research/Lesson-01-Identity-and-Privacy-Techniques.md`)
- [x] Lesson 02 Rogue Base Station Techniques Impersonation and Downgrade Evidence (`08-IMSI-Catcher-Attack-Surface-Research/Lesson-02-Rogue-Base-Station-Techniques-Impersonation-and-Downgrade-Evidence.md`)
- [x] Lesson 03 Signalling Techniques NAS RRC and Registration Weaknesses (`08-IMSI-Catcher-Attack-Surface-Research/Lesson-03-Signalling-Techniques-NAS-RRC-and-Registration-Weaknesses.md`)
- [x] Lesson 04 Infrastructure Techniques Configuration Interconnection Roaming Management Plane (`08-IMSI-Catcher-Attack-Surface-Research/Lesson-04-Infrastructure-Techniques-Configuration-Interconnection-Roaming-Management-Plane.md`)
- [x] Lesson 05 Evidence Grading Theoretical vs Demonstrated vs Documented (`08-IMSI-Catcher-Attack-Surface-Research/Lesson-05-Evidence-Grading-Theoretical-vs-Demonstrated-vs-Documented.md`)

## Module 09 - Cellular Privacy and Identity Threats

- [x] Lesson 01 Subscriber Tracking Threat Models (`09-Cellular-Privacy-and-Identity-Threats/Lesson-01-Subscriber-Tracking-Threat-Models.md`)
- [x] Lesson 02 Location Privacy and Metadata Leakage (`09-Cellular-Privacy-and-Identity-Threats/Lesson-02-Location-Privacy-and-Metadata-Leakage.md`)
- [x] Lesson 03 SUPI SUCI Privacy Research and Implementation Considerations (`09-Cellular-Privacy-and-Identity-Threats/Lesson-03-SUPI-SUCI-Privacy-Research-and-Implementation-Considerations.md`)
- [x] Lesson 04 Privacy Impact Assessment for Cellular Research (`09-Cellular-Privacy-and-Identity-Threats/Lesson-04-Privacy-Impact-Assessment-for-Cellular-Research.md`)

## Module 10 - IMSI Catcher Detection Research

- [x] Lesson 01 Detection Concepts and Observation Methodology (`10-IMSI-Catcher-Detection-Research/Lesson-01-Detection-Concepts-and-Observation-Methodology.md`)
- [x] Lesson 02 Cell Signal and Registration Indicators and Their Limits (`10-IMSI-Catcher-Detection-Research/Lesson-02-Cell-Signal-and-Registration-Indicators-and-Their-Limits.md`)
- [x] Lesson 03 False Positives False Negatives and Detection Confidence (`10-IMSI-Catcher-Detection-Research/Lesson-03-False-Positives-False-Negatives-and-Detection-Confidence.md`)
- [x] Lesson 04 Device Based Operator Side and Research Detection Compared (`10-IMSI-Catcher-Detection-Research/Lesson-04-Device-Based-Operator-Side-and-Research-Detection-Compared.md`)
- [x] Lesson 05 Detection Decision Flows and Synthetic Case Analysis (`10-IMSI-Catcher-Detection-Research/Lesson-05-Detection-Decision-Flows-and-Synthetic-Case-Analysis.md`)

## Module 11 - Telecom Network Forensics

- [x] Lesson 01 Forensic Fundamentals Evidence Sources and Integrity (`11-Telecom-Network-Forensics/Lesson-01-Forensic-Fundamentals-Evidence-Sources-and-Integrity.md`)
- [x] Lesson 02 Registration Authentication and Identity Records (`11-Telecom-Network-Forensics/Lesson-02-Registration-Authentication-and-Identity-Records.md`)
- [x] Lesson 03 CDR IPDR and Cell Identity Records with Synthetic Data (`11-Telecom-Network-Forensics/Lesson-03-CDR-IPDR-and-Cell-Identity-Records-with-Synthetic-Data.md`)
- [x] Lesson 04 Timeline Reconstruction Correlation and Reporting (`11-Telecom-Network-Forensics/Lesson-04-Timeline-Reconstruction-Correlation-and-Reporting.md`)
- [x] Lesson 05 Lawful Interception vs Security Investigation Boundaries (`11-Telecom-Network-Forensics/Lesson-05-Lawful-Interception-vs-Security-Investigation-Boundaries.md`)

## Module 12 - Cellular Security Assessment Methodology

- [x] Lesson 01 Planning Scope Rules of Engagement and Authorisation (`12-Cellular-Security-Assessment-Methodology/Lesson-01-Planning-Scope-Rules-of-Engagement-and-Authorisation.md`)
- [x] Lesson 02 Architecture Trust Boundary and Attack Surface Review (`12-Cellular-Security-Assessment-Methodology/Lesson-02-Architecture-Trust-Boundary-and-Attack-Surface-Review.md`)
- [x] Lesson 03 Protocol Authentication and Identity Privacy Review (`12-Cellular-Security-Assessment-Methodology/Lesson-03-Protocol-Authentication-and-Identity-Privacy-Review.md`)
- [x] Lesson 04 Controlled Validation Risk Assessment and Retesting (`12-Cellular-Security-Assessment-Methodology/Lesson-04-Controlled-Validation-Risk-Assessment-and-Retesting.md`)
- [x] Lesson 05 Professional Reporting for Telecom Security Research (`12-Cellular-Security-Assessment-Methodology/Lesson-05-Professional-Reporting-for-Telecom-Security-Research.md`)

## Module 13 - Telecom Security Tools and Hardware

- [x] Lesson 01 Research Hardware Evaluated Theoretically (`13-Telecom-Security-Tools-and-Hardware/Lesson-01-Research-Hardware-Evaluated-Theoretically.md`)
- [x] Lesson 02 Analysis Software Evaluated Theoretically (`13-Telecom-Security-Tools-and-Hardware/Lesson-02-Analysis-Software-Evaluated-Theoretically.md`)
- [x] Lesson 03 Simulated Core and RAN Platforms (`13-Telecom-Security-Tools-and-Hardware/Lesson-03-Simulated-Core-and-RAN-Platforms.md`)
- [x] Lesson 04 Offline Analysis Tools and Safe Use (`13-Telecom-Security-Tools-and-Hardware/Lesson-04-Offline-Analysis-Tools-and-Safe-Use.md`)

## Module 14 - Advanced 5G Cellular Security

- [x] Lesson 01 5G Identity Protection in Depth SUCI Deployment Considerations (`14-Advanced-5G-Cellular-Security/Lesson-01-5G-Identity-Protection-in-Depth-SUCI-Deployment-Considerations.md`)
- [x] Lesson 02 5G Roaming Interworking and LTE to 5G Transitions (`14-Advanced-5G-Cellular-Security/Lesson-02-5G-Roaming-Interworking-and-LTE-to-5G-Transitions.md`)
- [x] Lesson 03 Network Slicing Edge and Cloud Native Core Security (`14-Advanced-5G-Cellular-Security/Lesson-03-Network-Slicing-Edge-and-Cloud-Native-Core-Security.md`)
- [x] Lesson 04 Open RAN O RAN and Virtualised RAN Security (`14-Advanced-5G-Cellular-Security/Lesson-04-Open-RAN-O-RAN-and-Virtualised-RAN-Security.md`)
- [x] Lesson 05 5G Advanced Security and 6G Research Directions (`14-Advanced-5G-Cellular-Security/Lesson-05-5G-Advanced-Security-and-6G-Research-Directions.md`)

## Module 15 - Research Case Studies

- [x] Lesson 01 Historical IMSI Catcher Research What the Record Shows (`15-Research-Case-Studies/Lesson-01-Historical-IMSI-Catcher-Research-What-the-Record-Shows.md`)
- [x] Lesson 02 2G Identity Privacy Weaknesses in Published Research (`15-Research-Case-Studies/Lesson-02-2G-Identity-Privacy-Weaknesses-in-Published-Research.md`)
- [x] Lesson 03 LTE Identity Protection and False Base Station Research (`15-Research-Case-Studies/Lesson-03-LTE-Identity-Protection-and-False-Base-Station-Research.md`)
- [x] Lesson 04 SUCI and 5G AKA Security Research (`15-Research-Case-Studies/Lesson-04-SUCI-and-5G-AKA-Security-Research.md`)
- [x] Lesson 05 Rogue Base Station Detection Research (`15-Research-Case-Studies/Lesson-05-Rogue-Base-Station-Detection-Research.md`)
- [x] Lesson 06 Documented Telecom Vulnerabilities Reading the Record Critically (`15-Research-Case-Studies/Lesson-06-Documented-Telecom-Vulnerabilities-Reading-the-Record-Critically.md`)

## Completion

- Total lessons on disk: 83 (planned: 83).
- Verification: every lesson passes the course checks (21-section format, balanced Mermaid fences, no placeholder content).
- Earlier per-batch notes were removed from this file by request; the lesson list above is authoritative.

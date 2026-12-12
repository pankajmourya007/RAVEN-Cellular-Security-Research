# Glossary - IMSI-RAVEN

> Each lesson defines its terms at first use; this glossary consolidates the core vocabulary. Multi-generation identity terms are compared in Module 02 Lesson 05.

## A

| Term | Definition |
| --- | --- |
| A1 / E2 / O1 / O2 | O-RAN interfaces: non-RT policy, near-RT control, management, cloud resources (Module 14 Lesson 04) |
| A5 / GEA | GSM circuit/packet ciphering algorithm families, graded by generation class (Module 04 Lesson 01) |
| Abis / A | GSM BTS-BSC / BSC-MSC interfaces |
| Acceptable cell | Cell meeting minimum criteria only; may support limited service (Module 01 Lesson 06) |
| Adversary lane | A/B/C/D/E/F/G/class-c classification of the actor (RESEARCH-METHODOLOGY.md §5) |
| Aggregation threshold | Minimum group size before reporting a statistic (Module 09 Lesson 04) |
| AMF | Access and Mobility Management Function (5G NAS/mobility peer) |
| AS / NAS | Access Stratum (RAN-terminated security) / Non-Access Stratum (core-terminated UE signalling) |
| AUSF | Authentication Server Function (home AKA execution in 5G) |
| AuC | Authentication Centre (home credential store; HLR/HSS/UDM heritage) |
| AKA | Authentication and Key Agreement |

## B

| Term | Definition |
| --- | --- |
| Baseband | Signal shifted to zero centre for sampling (I/Q) |
| BCCH | GSM Broadcast Control Channel |
| Belief inventory (B-1…B-5) | UE trust items in impersonation models (Module 05 Lesson 02) |
| BSC / BTS | Base Station Controller / Base Transceiver Station (GSM) |
| BSSAP | BSC-MSC signalling (GSM) |

## C

| Term | Definition |
| --- | --- |
| CDR | Call/connection detail record |
| Camping | Idle UE residence on a cell for paging/service |
| Cipher key (CK/Kc) | Session confidentiality key material (role names only) |
| CSFB | Circuit-switched fallback for voice (TS 23.272) |
| Completeness argument | Source/retention/filter/control justification for absence claims |
| Confidence (detection) | Qualitative level with stated grounds (Module 10 Lesson 03) |
| Correlation level | Coincidence / mechanism-consistent / supported causation (Module 11 Lesson 04) |
| CU / DU | Centralised / Distributed Unit in split NG-RAN |

## D

| Term | Definition |
| --- | --- |
| Diameter | AAA signalling protocol on LTE core/roaming interfaces |
| Domain security | Operator-internal protection policy (profiles, segmentation) |
| Downgrade | Negotiation, regime, or interworking reversion (three senses, Module 05 Lesson 03) |

## E

| Term | Definition |
| --- | --- |
| eNodeB / gNodeB | LTE / NR base station |
| EPS | Evolved Packet System (LTE + EPC) |
| EMM / ESM | EPS mobility / session management NAS sublayers |
| Evidence register | Structured custody record (Module 11 Lesson 01) |

## F

| Term | Definition |
| --- | --- |
| False cell / rogue base station | Base-station presentation without legitimate core anchoring (Module 03 taxonomy) |
| F1 | CU-DU interface (NG-RAN) |
| Failure-path policy | Response set after authentication failures (retry/resync/re-identify/refuse) |

## G

| Term | Definition |
| --- | --- |
| GMM / MM | GPRS / circuit mobility management (2G/3G NAS) |
| GTP-C / GTP-U | GPRS tunnelling control / user plane |
| GUTI / GUMMEI | LTE temporary identity / its MME-routing part (5G: 5G-GUTI/GUAMI) |

## H

| Term | Definition |
| --- | --- |
| HLR / HSS | Home subscriber database generations (2G/3G / 4G) |
| Home confirmation | AUSF verification of the serving-computed quantity (5G) |
| HR / LBO | Home-routed / local-breakout user plane in roaming |
| HXRES-class | Serving-side comparison quantity name (no values) |

## I

| Term | Definition |
| --- | --- |
| IMEI / IMEISV | Equipment identity (model+serial+check digit) / with software version |
| IMSI | International Mobile Subscriber Identity (MCC+MNC+MSIN) |
| Integrity (message) | Tamper detection for a peer (hop-scoped) |
| Interworking | Planned multi-system coexistence with context translation |
| I/Q | In-phase/quadrature complex baseband representation |

## K-L

| Term | Definition |
| --- | --- |
| K / Ki | Long-term subscriber key (naming by generation) |
| K1-K3 (downgrade) | Path admitted / selection lands / presentation yields conjuncts |
| LDC-1…5 | Legacy dependency chain (capability, admission, anchoring/voice, steering, presentation rows) |
| Ladder (protection) | Four-state ordering from cleartext permanent presentation to concealed presentation with lifecycle |
| Luhn check digit | IMEI transcription check only (not security) |

## M-N

| Term | Definition |
| --- | --- |
| M-GSM / M-LTE / M-SA / M-COMP | Threat-model instantiations per path set |
| MAP | Mobile Application Part (SS7 signalling) |
| MCC / MNC / MSIN | IMSI components |
| ME / UE | Mobile Equipment / User Equipment |
| MIB / SIB | Broadcast information blocks (LTE/NR) |
| Mutual AKA | UE verifies network tokens as well as proving itself (UMTS onward) |
| N26 | MME-AMF interworking reference point |
| N-0/N-1/N-2 | Selection landing classes (no movement / same regime / weaker regime) |
| NDS/AF | Network domain security authentication framework (PKI for TLS) |

## O-P

| Term | Definition |
| --- | --- |
| O-RAN | Open RAN alliance architecture (O-RU/O-DU/O-CU, RIC, SMO) |
| Observer class | A/B/V/H/L/P taxonomy of who observes with what standing (Module 09 Lesson 01) |
| Path set | All regime paths reachable by a population |
| P-TMSI | Packet-domain TMSI (GPRS/UMTS) |
| PFCP | Packet Forwarding Control Protocol (SMF-UPF) |
| PLMN | Public Land Mobile Network (MCC+MNC) |
| PIA | Privacy Impact Assessment (Module 09 Lesson 04) |
| Presentation phase | P3 identity conveyance before AKA |

## Q-S

| Term | Definition |
| --- | --- |
| RRC | Radio Resource Control (AS control protocol) |
| Registration Area | 5G idle mobility area |
| RIC / xApp / rApp | RAN intelligent controller with policy applications |
| S-NSSAI | Slice identifier |
| SA / NSA | Standalone (5GC) / Non-standalone (LTE-anchored) 5G |
| SBI | Service-Based Interface (HTTP/2 over TLS) |
| SEPP | Inter-PLMN SBI security proxy |
| SGSN / MSC | 2G/3G packet / circuit serving nodes |
| SMF / UPF | 5G session management / user plane functions |
| SQN | Sequence number state for AKA freshness |
| SRES / RES | Authentication response classes |
| SUCI | Subscription Concealed Identifier (concealed SUPI) |
| SUPI | Subscription Permanent Identifier (5G; dominantly IMSI-form) |

## T-Z

| Term | Definition |
| --- | --- |
| TB-1…TB-5 | Trust boundaries (air, RAN-internal, RAN-core, core/home, inter-operator) |
| TMSI | Temporary Mobile Subscriber Identity |
| Triplet / Quintuplet | GSM / UMTS authentication bundles |
| Trust ledger (T-1…T-7) | Assumption rows with reform status (Module 03 Lesson 07) |
| UDM / UDR | Unified Data Management / Repository (5GC home) |
| USIM | Universal Subscriber Identity Module application |
| UICC | Universal Integrated Circuit Card platform |
| VLR | Visitor Location Register |
| VoLTE / VoNR | Voice over LTE / NR (IMS) |
| Vector | Authentication material batch (custody item) |

---

*Consolidated from Modules 01-15; per-term lesson references omitted for brevity. Full identity comparison: Module 02 Lesson 05. Evidence vocabulary: RESEARCH-METHODOLOGY.md.*

# 5G-RAVEN References

This document is the course-level reference baseline. Lessons cite the specific documents they rely on, with version and clause where applicable. The rules below govern every citation in the course; a reference that cannot be verified is labeled unverified and must not be presented as established evidence.

## Citation rules

1. **Primary sources first.** 3GPP specifications, ETSI-published 3GPP PDFs, IETF RFCs, NIST publications, ENISA reports, GSMA documents, vendor security advisories, CVE records, and peer-reviewed papers take precedence over secondary summaries.
2. **Version is part of the claim.** Record the specification number, release, version and, where the publisher provides it, the upload or publication date. 3GPP specifications are under change control; applying a result from one release to another requires comparing the relevant clauses.
3. **No fabricated identifiers.** CVE identifiers, affected versions, patch status and exploit availability are recorded only from the CVE record or vendor advisory. Synthetic scenarios receive no CVE, CVSS score or product attribution.
4. **Evidence grading travels with the claim.** Each substantive research claim is classifiable as: confirmed vulnerability, vendor-reported vulnerability, academically demonstrated result, independently reproduced issue, potential weakness, theoretical attack, or unverified claim.
5. **Date sensitivity.** State when a source is outdated relative to the current release in use, and re-check specification history pages before citing a "current" version.

## 3GPP specifications (pinned baseline)

The pinned versions below are the course baseline. Each lesson records the exact version consulted; re-check the 3GPP specification history for the current version before making a currency claim.

| Document | Title | Baseline version | Link |
| --- | --- | --- | --- |
| TS 23.501 | System architecture for the 5G System (5GS) | Release 17, v17.10.0 | [ETSI PDF](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/17.10.00_60/ts_123501v171000p.pdf) |
| TS 33.501 | Security architecture and procedures for 5G System | Release 17, v17.12.0 (uploaded 2024-01-04 per 3GPP history) | [ETSI PDF](https://www.etsi.org/deliver/etsi_ts/133500_133599/133501/17.12.00_60/ts_133501v171200p.pdf) |
| TS 29.500 | Technical Realization of Service Based Architecture; Stage 3 | See 3GPP history page for current version | [Specification history](https://www.3gpp.org/dynareport/29500.htm) |

Specifications referenced by later modules (to be pinned with version and clause at time of writing, not in advance):

- TS 38.413 — NG Application Protocol (NGAP), N2.
- TS 38.331 — Radio Resource Control (RRC).
- TS 24.501 — NAS protocol for 5GS.
- TS 29.244 — PFCP.
- TS 29.281 — GTP-U.
- TS 23.502 — Procedures for the 5G System.
- ETSI TS 133 501 mirrors when accessed through ETSI deliverables.

## IETF RFCs used by the course

| RFC | Title | Relevance |
| --- | --- | --- |
| RFC 3261 | SIP: Session Initiation Protocol | IMS signaling |
| RFC 3550 | RTP: A Transport Protocol for Real-Time Applications | Media transport context |
| RFC 6733 | Diameter Base Protocol | Legacy/interworking authentication context |
| RFC 6749 | The OAuth 2.0 Authorization Framework | SBI access-token framework (profiled in TS 33.501) |
| RFC 7519 | JSON Web Token (JWT) | Access-token format |
| RFC 8446 | The Transport Layer Security (TLS) Protocol Version 1.3 | Transport security context |
| RFC 9113 | HTTP/2 | SBI transport framing |

## NIST and general assessment guidance

- NIST SP 800-115, *Technical Guide to Information Security Testing and Assessment*, September 2008. General information-security testing guidance; it is not 5G-specific normative guidance. Publication record: https://csrc.nist.gov/pubs/sp/800/115/final

## Abbreviated source register by module

Modules record full citations inside each lesson. The register below records only the source *families* each module is expected to use; it is not a bibliography and introduces no unverified documents.

- **01 Fundamentals:** 3GPP TS 23.501, TS 33.501; NIST SP 800-115; peer-reviewed formal analysis (Basin et al., ACM CCS 2018, author manuscript arXiv:1806.10360v4).
- **02 Architecture and trust boundaries:** TS 23.501, TS 33.501, TS 23.502.
- **03 Protocol security:** TS 24.501, TS 38.331, TS 38.413, TS 29.244, TS 29.281, TS 29.500; IETF RFCs above.
- **04 5G Core research:** TS 23.501, TS 33.501, relevant stage-3 service specifications per function; vendor advisories where a product claim is made.
- **05 RAN security:** TS 38.331, TS 38.413, TS 33.501; O-RAN Alliance specifications where Open RAN is discussed, cited by document and version.
- **06 Identity and authentication:** TS 33.501, TS 24.501; RFC 5448 (EAP-AKA').
- **07 SBA and API security:** TS 29.500, TS 33.501; RFCs 6749, 7519, 8446, 9113.
- **08 Attack-surface research:** TS 23.501; GSMA FS-series security documents (cited by number and version when used); ENISA telecom reports.
- **09 Attack techniques:** published research and incident reports, each graded by evidence class; GSMA FS.11 (SS7/Diameter interconnect guidance) cited by version when used.
- **10 Vulnerability research:** CVE Program records, CWE, CVSS v4.0 specification (FIRST), vendor advisories, CISA advisories.
- **11 Assessment methodology:** NIST SP 800-115 (general), TS 33.501 requirements, organizational RoE practice.
- **12 Forensics and evidence:** TS 33.501 lawful-interception references where relevant; records terminology per TS 23.501/23.502; chain-of-custody practice from general forensic standards as cited per lesson.
- **13 Tools and hardware:** official tool documentation (Wireshark, tcpdump, Ghidra, GNU Radio, project documentation for Open5GS/free5GC/UERANSIM/srsRAN) cited at documentation level only; no installation or configuration content.
- **14 Advanced research:** O-RAN specifications, 3GPP 5G-Advanced releases as published, peer-reviewed cloud-native security research.
- **15 Case studies:** peer-reviewed papers, official advisories and documented incident reports only, each with full provenance.

## Maintaining this register

When a lesson introduces a new pinned version or a new primary source, add the citation to that lesson's reference section first. Update this file only when the course baseline itself changes, and record the change (document, old version, new version, date checked) here.

## Baseline change log

- Initial baseline (Batch 01): TS 23.501 v17.10.0, TS 33.501 v17.12.0, TS 29.500 via 3GPP history page, NIST SP 800-115, Basin et al. ACM CCS 2018.

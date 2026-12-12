# 5G-RAVEN Attack Surface Map

This map is the course-level inventory of 5G security research surfaces. It organizes *where claims can be made and what evidence each surface requires*. It is not a list of confirmed vulnerabilities: an entry identifies a surface, its trust boundary and the evidence appropriate to a finding there. Lessons across Modules 01–15 develop each surface with specification citations and evidence grading. A “Covered” status means the referenced lessons address the surface; it does not confirm a vulnerability in any deployment.

## How to read this map

For each surface: the **boundary** names who relies on whom; **decision** names the security decision made there; **evidence** names the record class that can support a finding. A finding recorded without its surface's evidence class is out of scope for that surface.

## 1. Radio access boundary (UE ↔ gNB)

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| RRC signaling and access-stratum security | UE relies on gNB configuration; gNB relies on UE capability signaling | Radio configuration and access-stratum security context | RRC procedure records; security-context establishment records | Covered — Module 05 |
| Initial access and registration origin | Serving network relies on the attaching UE's presented identity material | Acceptance of initial access signaling for further processing | AMF registration outcomes per attempt, minimized | Covered — Modules 02, 05 |

## 2. NAS boundary (UE ↔ AMF)

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| Registration and mobility management | AMF relies on UE identity and subscription data via home network | Registration accepted/denied | NAS procedure records linked to authentication outcome | Covered — Modules 03, 06 |
| Primary authentication support | AMF/AUSF rely on UDM-supplied authentication data | Authentication success/failure handling | Authentication outcome records; failure-handling policy | Covered — Module 06 |
| Session-management signaling relay | SMF relies on AMF-relayed NAS session requests as authorized by subscription | PDU session establishment decision | SMF session records linked by procedure reference | Covered — Modules 03, 04 |

## 3. N2/N3 transport boundary (gNB ↔ core)

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| N2 NGAP association | AMF relies on gNB signaling; gNB relies on AMF responses | Association and interface management | NGAP association history | Covered — Module 03 |
| N3 user-plane transport | UPF relies on gNB-encapsulated traffic matching installed rules | Forwarding per tunnel and rules | UPF forwarding records against installed rules | Covered — Modules 03, 04 |

## 4. Core control boundary (NF ↔ NF, SBI)

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| NRF registration and discovery | Consumers rely on NRF profile integrity | Profile registration; service discovery results | NRF profile-change and discovery logs | Covered — Modules 04, 07 |
| Producer operation authorization | Producer relies on consumer identity and token claims | Permit/deny per operation | Producer decision records with operation and identity reference | Covered — Module 07 |
| AUSF/UDM authentication-data handling | AUSF relies on UDM data; UDM relies on UDR subscription data | Authentication material generation and serving | Data-governance review; minimized, access-controlled records | Covered — Modules 04, 06 |
| PCF policy decisions | Enforcement points rely on PCF policy output | Policy provision and updates | Policy decision records against approved policy | Covered — Module 04 |
| NSSF slice selection guidance | AMF relies on NSSF guidance within operator policy | Slice selection/assistance | Selection records against slice policy | Covered — Modules 02, 04 |
| NEF northbound exposure | NEF relies on external application authorization | Capability exposure decisions | Exposure decision logs | Covered — Modules 04, 07 |

## 5. Session and forwarding boundary (SMF ↔ UPF, N4)

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| PFCP rule installation | UPF relies on SMF-installed rules | Rule acknowledgment and application | PFCP session records; rule-installation outcomes | Covered — Modules 03, 04 |
| UPF forwarding enforcement | Operator relies on UPF to forward only per rules | Packet forwarding per session rules | Forwarding counters/records per session reference | Covered — Module 04 |

## 6. Identity and subscription boundary

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| SUPI concealment (SUCI) | UE relies on configured home-network public key; network relies on concealed identifier handling | Concealed-identifier generation and de-concealment in home network | Configuration review under authorization; synthetic-identity exercises | Covered — Module 06 |
| Temporary identifier handling | Serving network relies on UE and network consistent 5G-GUTI assignment | Temporary identifier allocation and reuse | Allocation-policy review; minimized procedure records | Covered — Module 06 |
| Equipment identity (PEI/IMEI) | Network relies on presented equipment identifier | Device identification for service decisions | Procedure records naming the decision the PEI informed | Covered — Module 06 |
| Authentication failure handling | Network relies on counters and backoff policy | Lockout, retry and alerting decisions | Failure-outcome aggregates; policy review | Covered — Modules 06, 11 |

## 7. Roaming and interconnect boundary

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| Home/visited authentication trust | Visited network relies on home-network authentication outcomes | Roaming registration acceptance | Home/visited outcome correlation with stated keys | Covered — Modules 02, 09 |
| Legacy interconnect (Diameter, SS7-era signaling) | Operators rely on partner signaling assertions | Inter-operator signaling acceptance | Interconnect screening and decision records | Covered — Module 09 |
| IMS/SIP service boundary | IMS relies on authenticated subscriber registration | SIP service authorization | IMS registration and SIP outcome records | Covered — Module 03 |

## 8. Management and platform boundary

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| NF management plane | Administrators and automation rely on management authentication | Configuration change authorization | Change records against approved change tickets | Covered — Modules 04, 08 |
| Cloud-native platform (containers, orchestration) | Network functions rely on platform isolation and image integrity | Workload placement and privilege | Platform configuration review; supply-chain verification records | Covered — Modules 08, 14 |
| Network slicing isolation | Tenants/slices rely on isolation enforcement | Cross-slice access decisions | Slice policy review; per-slice decision records | Covered — Modules 02, 14 |
| MEC application exposure | Edge platform relies on application authorization | Application onboarding and traffic access | Onboarding decision records | Covered — Module 14 |

## 9. Evidence and logging boundary

| Surface | Boundary | Decision | Evidence class | Status |
| --- | --- | --- | --- | --- |
| NF operational logs | Investigators rely on log integrity, completeness and clock discipline | Event recording and retention | Log-integrity review; export provenance statement | Covered — Module 12 |
| Charging and detail records (CDR/IPDR-class) | Billing and investigation rely on record-generation rules | Record creation per session/call data | Record samples against generation specification (synthetic data only in course examples) | Covered — Module 12 |

## Course-level diagram

```mermaid
flowchart LR
  UE[UE] <--> G[gNB]
  G <-->|N2 NGAP| AMF[AMF]
  AMF <--> AUSF[AUSF]
  AUSF <--> UDM[UDM]
  UDM <--> UDR[UDR]
  AMF <--> SMF[SMF]
  SMF <-->|N4 PFCP| UPF[UPF]
  G <-->|N3| UPF
  subgraph SBA[SBI trust zone - NF to NF]
    AMF --- NRF[NRF]
    SMF --- PCF[PCF]
    AMF --- NSSF[NSSF]
    NEF[NEF] --- EXT[External applications]
  end
  MGMT[Management plane] -. administration .-> AMF
  MGMT -. administration .-> SMF
```

Logical diagram only. Physical placement, administrative ownership and deployment-specific controls require deployment evidence and are not asserted by this map.

## Sources

- 3GPP TS 23.501 (architecture, reference points N2/N3/N4/N6, SBA), TS 33.501 (security architecture), TS 29.500 (SBI realization) — pinned versions in REFERENCES.md.
- RESEARCH-METHODOLOGY.md governs evidence grading for every surface above.

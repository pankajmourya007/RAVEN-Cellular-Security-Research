# 5G Telecom Security — Mentor Research Track

> **How this track differs from the base course (folders 01–12):** The base course taught architecture, protocols, identity, tracing/defense at lesson level. This track is the *researcher* layer on top: spec-traceability, threat modelling per interface, evidence grading (fact vs. published research vs. documented vulnerability vs. theoretical attack), and independent research workflow. Nothing here replaces the base lessons — it deepens them.

**Ethical boundary (applies to every module):** Research uses 3GPP/ETSI/GSMA primary sources, published academic work, offline captures, synthetic identities (e.g., test IMSI ranges in shielded labs), and explicitly authorized environments only. No unauthorized interception, no live-network signaling manipulation, no rogue-transmitter guidance against public infrastructure.

---

## 1. Complete Research Roadmap (Beginner → Advanced)

```mermaid
flowchart TB
    subgraph P0["Phase 0 — Foundations (mostly DONE in base course)"]
        A1["M1: 5G architecture & trust boundaries"]
        A2["M2: SA vs NSA, CUPS, SBA mental model"]
    end
    subgraph P1["Phase 1 — Protocols at message level"]
        B1["M3: NAS + RRC"]
        B2["M4: NGAP (N2) + PFCP (N4) + GTP-U (N3)"]
        B3["M5: SBI — HTTP/2, REST, OAuth2, TLS"]
    end
    subgraph P2["Phase 2 — Identity & authentication security"]
        C1["M6: 5G-AKA, SUCI/ECIES, key hierarchy"]
        C2["M7: Identity privacy research & limits"]
    end
    subgraph P3["Phase 3 — Attack-surface research"]
        D1["M8: RAN / rogue-BS threat models"]
        D2["M9: Core/SBI/API attack surface"]
        D3["M10: Slicing, roaming, interconnect"]
    end
    subgraph P4["Phase 4 — Vulnerability research craft"]
        E1["M11: Reading CVEs & advisories critically"]
        E2["M12: Spec fuzzing/offline analysis hypotheses (theory)"]
        E3["M13: Evidence grading & reporting (security-reporting skill)"]
    end
    P0 --> P1 --> P2 --> P3 --> P4
```

**Status key:** ✅ covered in base course at lesson level · 🔶 covered, needs research-depth revisit · ⬜ not yet covered

| Module | Topic | Base-course coverage | Mentor-track depth still needed |
|---|---|---|---|
| M1 | Architecture & trust boundaries | ✅ 01/L01–L04, 02/L01–L05 | Per-NF trust-boundary analysis, SA/NSA security comparison |
| M2 | SA vs NSA, CUPS, SBA | ✅ 02/L04–L05 | TS 23.501 options, interworking security pitfalls |
| M3 | NAS + RRC | ✅ 03/L01–L02 | Message-field-level security analysis, downgrade research |
| M4 | NGAP / PFCP / GTP-U | 🔶 03/L03 (PFCP/GTP-U); NGAP only named | NGAP procedure security, N2/N3/N4 exposure analysis |
| M5 | SBI HTTP/2/REST/OAuth2/TLS | ✅ 03/L04, 07/L05 | OAuth2 scope/consent analysis, NRF discovery abuse models |
| M6 | 5G-AKA, SUCI, keys | ✅ 04/L01–L04 | ECIES/null-scheme analysis, SQN/sync-failure research |
| M7 | Identity privacy | ✅ 04/L04, 08/L01 | Published attack papers, residual linkability (GUTI, timing) |
| M8 | RAN / rogue BS | 🔶 08/L01 (threat model only) | Academic results: 5G vs 4G rogue-BS feasibility grading |
| M9 | Core/SBI/API surface | 🔶 07/L05, 08/L04, 11/L03 | Per-service API threat models (Na­mf, Nsmf, Nudm, Nnef) |
| M10 | Slicing/roaming/interconnect | 🔶 02/L05, 07/L03–L04 | SEPP/PRINS, slice-isolation evidence grading |
| M11 | CVE/advisory research | ⬜ | Full workflow + first worked examples |
| M12 | Offline hypothesis testing | ⬜ | Synthetic/offline validation design (no live targets) |
| M13 | Reporting | ⬜ | Apply security-reporting finding structure to 5G cases |

**Recommended study order:** M1 → M2 → M6 (identity early — it anchors everything) → M3 → M4 → M5 → M7 → M8 → M9 → M10 → M11 → M12 → M13. Protocols before attack-surface research; evidence grading (M13 habits) from day one.

---

## 2. Visual Overview — 5G Standalone Architecture & Trust Boundaries

```mermaid
flowchart LR
    subgraph UEzone["UE zone — subscriber device"]
        UE["UE<br/>USIM/eSIM"]
    end
    subgraph RANzone["RAN zone — radio access (semi-trusted)"]
        GNB["gNodeB<br/>CU + DU"]
    end
    subgraph COREzone["5GC zone — operator core (trusted, segmented)"]
        AMF["AMF<br/>access & mobility"]
        SMF["SMF<br/>session control"]
        AUSF["AUSF / UDM / UDR<br/>auth & subscription"]
        PCF["PCF<br/>policy"]
        NRF["NRF<br/>discovery"]
        NSSF["NSSF<br/>slice selection"]
        NEF["NEF<br/>exposure"]
    end
    subgraph Uplane["User-plane zone"]
        UPF["UPF<br/>packet forwarding"]
    end
    subgraph EXT["External"]
        DN["Data networks / AF"]
        HPLMN["Home PLMN (roaming)"]
    end
    UE -->|"Uu: NR radio<br/>NAS inside RRC"| GNB
    GNB -->|"N2: NGAP + SCTP<br/>control"| AMF
    GNB -->|"N3: GTP-U/UDP<br/>user plane"| UPF
    SMF -->|"N4: PFCP<br/>control of UPF"| UPF
    AMF <-->|"SBI: HTTP/2 + TLS<br/>Namf/Nausf/Nudm"| AUSF
    AMF <--> SMF
    SMF <--> PCF
    UPF --> DN
    AF["Application Function"] --> NEF
    NEF -.->|"N33 via SEPP"| HPLMN
```

**Reading the diagram as a security researcher:** every arrow is a place to ask three questions — (1) *who* is allowed to talk (identity/authentication), (2) *what* protects the channel (TLS? SCTP association? IPsec? nothing specified?), and (3) *what breaks* if the sender lies (preconditions, impact, evidence). The dashed roaming boundary (SEPP per TS 33.501 §6.x / TS 29.513 lineage) is the classic example: inside the PLMN, SBI mutual TLS is the baseline assumption; across PLMNs, the SEPP must additionally filter/modify application-layer signalling (PRINS) because the peer network is only *partially* trusted.

**NSA vs SA in one line:** In NSA (Option 3/3a/3x), the gNB is anchored to a 4G EPC — the “5G core” functions above mostly don't exist yet; security inherits LTE AKA (EPS-AKA) and the IMSI-catcher exposure profile of 4G until the network migrates to SA. Always ask which option a paper's results apply to.

---

## 3. Module 1 — Understanding 5G Network Architecture (in depth)

### 1. Concept — what 5GS actually is
The 5G System (5GS) is a *system*, not a radio: NG-RAN (gNBs) + 5G Core (5GC) + UE + supporting functions, defined mainly in **TS 23.501** (architecture, stage 2) and **TS 23.502** (procedures, stage 2). The single most important architectural idea for security is **control/user-plane separation (CUPS)**: the SMF decides *how* packets should be forwarded; the UPF actually forwards them under PFCP control (N4). Decisions and traffic take different paths, are scaled and placed independently, and fail differently.

### 2. Purpose — why it's built this way
- **Flexibility:** UPFs can sit at the edge (low latency) while AMF/SMF stay central.
- **Slicing:** multiple logical networks (S-NSSAIs) over shared physical infrastructure — isolation becomes a *security requirement*, not a nicety (TS 33.501, TR 33.841 study on slice security).
- **Cloud-native core:** control-plane NFs are service producers/consumers over HTTP/2 SBI (TS 29.500 series), discoverable via NRF — which imports the whole web-API security problem space into telecom.

### 3. Internal working — the two journeys every UE makes
**Journey A — Registration (control plane):** UE → (NAS, via gNB) → AMF. AMF triggers primary authentication (5G-AKA, §M6) via AUSF/UDM, establishes NAS security context (integrity, optionally ciphering), and registers the UE. Only *after* authentication does the network trust NAS signalling enough to act on it.

**Journey B — PDU session (control decides, user plane flows):** UE requests a PDU session (NAS) → AMF → SMF selection → SMF ↔ PCF (policy/charging rules) → SMF programs UPF(s) via PFCP (packet detection/forwarding rules) → gNB configured via NGAP → user traffic flows Uu → N3 (GTP-U) → UPF → DN.

```mermaid
sequenceDiagram
    participant UE as UE
    participant G as gNB
    participant A as AMF
    participant U as AUSF/UDM
    participant S as SMF
    participant P as UPF
    UE->>G: RRC setup + NAS Registration Request (SUCI/GUTI)
    G->>A: NGAP Initial UE Message
    A->>U: Nausf authentication (5G-AKA vectors)
    U-->>A: auth vector (RAND, AUTN, XRES*, KAUSF)
    A->>UE: NAS Authentication Request (RAND, AUTN)
    UE->>UE: verify AUTN, compute RES*, keys (USIM)
    UE-->>A: NAS Authentication Response (RES*)
    Note over A,UE: NAS security mode → K_NASint/enc, K_RRC, K_UP derived
    UE->>A: NAS PDU Session Establishment Request
    A->>S: Nsmf_PDUSession_Create
    S->>P: PFCP Session Establishment (rules)
    P-->>S: PFCP Session Establishment Response
    S-->>A: session created (N2 unsent: NGAP PDU Session Resource Setup)
    A->>G: NGAP PDU Session Resource Setup Request
    Note over UE,G: user plane live: Uu → N3 GTP-U → UPF → DN
```

*(Simplified from TS 23.502 §4.2 procedures; message names/optionality are release- and deployment-dependent — verify against the current release before citing.)*

### 4. Architecture — the NFs and why each is a security interest
| NF | Job (one line) | Security interest |
|---|---|---|
| AMF | NAS termination, mobility, access authz | First core contact; NGAP trust in gNB |
| SMF | PDU sessions, UPF programming | PFCP control trust; policy enforcement point |
| UPF | Forwarding, QoS, lawful intercept tap point | GTP-U exposure; rule programming abuse impact |
| AUSF/UDM/UDR | Auth vectors, subscription data | Crown jewels: long-term keys never leave UDM/USIM |
| PCF | Policy & charging rules | Rule manipulation → billing/QoS impact |
| NRF | NF discovery (signing of profiles) | Discovery spoofing → traffic redirection models |
| NSSF | Slice selection assistance | Slice-selection manipulation models |
| NEF | Controlled exposure to AFs | Northbound API authz is the whole ballgame |
| SEPP | Roaming SBI edge (PRINS) | Inter-PLMN trust filtering |

### 5. Communication — reference points vs SBI
Reference points (N2 NGAP/SCTP, N3 GTP-U, N4 PFCP, N6 to DN) are *point-to-point* and historically trusted-by-network-segment. SBI interfaces are *service-based* (producer/consumer roles, HTTP/2, JSON, OAuth2 tokens from NRF per TS 33.501 §6.3 / TS 29.510). This split is the core research insight: **RAN/core reference points assume a trusted transport domain; SBI assumes a zero-trust API domain.** Most published core-network research exploits gaps where an implementation forgot which world it was in.

### 6. Security — what the specs actually mandate (TS 33.501)
- Primary authentication: 5G-AKA with mutual authentication and home-network confirmation.
- Identity privacy: SUCI = ECIES-encrypted SUPI under the home network public key (fallback: null scheme — a documented weak configuration, see M6/M7).
- NAS/RRC security: integrity mandatory direction, ciphering negotiated; key hierarchy K → K_AMF → K_NAS/K_RRC/K_UP (TS 33.501 §6.9, Annex A).
- SBI: TLS mutual authentication + OAuth2 authorization (TS 33.501 §6.3).
- Roaming: SEPP with application-layer filtering.

### 7. Weaknesses — classes, not magic bullets
Exposed/misconfigured SBI or management endpoints; weak/absent NF authorization in implementations; GTP-U/N3 or PFCP reachable from untrusted segments; slice-isolation failures in shared UPFs; roaming interconnect trust (SS7/Diameter/GTP legacy + SEPP misconfiguration). **Label discipline:** these are *risk classes from specifications and published research*, not claims about any specific operator network.

### 8. Research — what to read first
- TS 33.501 (security architecture) and TR 33.841 (slice security study) — normative baseline.
- Rupprecht et al., *Breaking 5G Mobile Internet* (USENIX Security 2020) — NAS/RRC implementation & spec-analysis findings (published research; testbed-based).
- Meyer et al., *5G Security Competence* / SBA analyses — search and grade claims before citing.

### 9. Red-team perspective (analytical, not operational)
For each interface ask: *What is the trust assumption? What identity proof exists? What happens with a malformed-but-authenticated message? What happens unauthenticated?* — then grade the answer: spec fact / published demonstration / hypothesis. That grading habit is the difference between research and folklore.

### 10. Defensive perspective
Segment N2/N3/N4 transport; enforce mTLS + OAuth2 on SBI; inventory NFs and exposed ports; monitor PFCP session anomalies, SBI 4xx spikes, authentication-failure rates; protect UDM/AUSF credentials as tier-0 assets. (Your base course 11/L03 covers hardening checklists.)

### 11. References
- 3GPP TS 23.501 — System architecture for the 5G System — https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502 — Procedures for the 5G System — https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501 — Security architecture and procedures for 5G — https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 38.300 — NR and NG-RAN overall description — https://www.3gpp.org/dynareport/38300.htm
- Your base lessons: `01-5G-Fundamentals/`, `02-5G-Architecture/`

### 12. Knowledge check *(answer in your own words next session — I'll grade against the specs)*
1. A UE shows the 5G icon on an NSA network. Which parts of the diagram above *don't exist* in that network, and what identity system is in use instead?
2. The SMF is compromised (single-NF compromise model). Trace exactly which user-plane effects follow via PFCP, and which do *not* — and why K_AMF-derivation limits the blast radius for NAS.
3. Why does TS 33.501 require *both* mutual TLS *and* OAuth2 on SBI? What does each control stop that the other doesn't?
4. A paper claims “5G SUPI is always encrypted.” Using TS 33.501's null-scheme provisions, state the precise conditions under which that claim is false, and label each part fact vs. inference.

---

## 4. Primary Sources to Become Fluent In
| Series | What it governs | Start with |
|---|---|---|
| TS 23.xxx | System architecture & procedures (stage 2) | 23.501, 23.502, 23.228 (IMS) |
| TS 24.xxx | NAS / signalling protocols (stage 3) | 24.501 (5GS NAS) |
| TS 29.xxx | SBI services & core protocols | 29.500–29.503 (SBA framework), 29.244 (PFCP), 29.281 (GTP-U) |
| TS 33.xxx | Security | 33.501 (security architecture), 33.841 (slicing study) |
| TS 38.xxx | NR / NG-RAN | 38.300, 38.331 (RRC), 38.413 (NGAP) |
| ETSI / GSMA / ENISA | Operator & regulatory guidance | GSMA security pages; ENISA telecom threat landscape |

**Reading a spec like a researcher:** find the clause, note release/version, check change history for security-relevant CRs, and never cite a secondary summary when the normative clause is one search away.

## 5. Progress Tracker
- ✅ Base course 01–12 completed (per COURSE-ROADMAP.md, Dec 6)
- 🔄 Mentor track: M1 in progress (this document)
- ⬜ Next: answer Knowledge Check 1–4 → M2 (SA/NSA security comparison) → M6 (5G-AKA deep dive)
- Papers reviewed: *(none yet in this track)* · Specs studied: TS 23.501/23.502/33.501 (via base course)

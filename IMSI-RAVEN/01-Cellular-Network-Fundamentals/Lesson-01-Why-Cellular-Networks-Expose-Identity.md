# Lesson 01: Why Cellular Networks Expose Identity — Generations, Trust Boundaries, and the Research Problem

## 1. Learning Objectives

After completing this lesson, the learner will be able to:

1. Explain, in precise terminology, why a cellular network must identify a subscriber before it can authenticate, authorise, and serve that subscriber.
2. Distinguish the permanent subscriber identity, temporary identities, equipment identity, and concealed identity used across 2G, 3G, 4G, and 5G systems.
3. Describe the principal trust boundaries in a cellular system: between User Equipment (UE) and the Radio Access Network (RAN), within the RAN, between RAN and core network, within the core, and between operators.
4. Explain why a UE that has not yet established a security context cannot fully authenticate the network that is asking it to identify itself, and why this ordering creates a structural privacy problem.
5. Classify identity-exposure claims by evidence grade: standardised behaviour, implementation-dependent behaviour, experimentally demonstrated research, documented incident, or hypothetical scenario.
6. State what this course does and does not cover, and identify the legal and ethical boundaries that govern cellular security research.

## 2. Introduction

An IMSI catcher is, at its core, a device that behaves like a cellular base station in order to induce User Equipment (UE) — handsets, modules, and other cellular devices — to identify themselves to it. The name derives from the International Mobile Subscriber Identity (IMSI), the permanent subscriber identifier used in Global System for Mobile Communications (GSM), Universal Mobile Telecommunications System (UMTS), and Long Term Evolution (LTE) systems. To understand why such a device can work at all, and why later generations are harder to attack in this way, the researcher must first understand three things: how cellular networks identify subscribers, how UE and network establish trust, and where those trust relationships are weakest.

This lesson establishes that foundation. It explains normal operation before discussing weaknesses, following the course principle that a weakness cannot be evaluated without the mechanism it affects. Later modules treat each mechanism in depth: subscriber identity in Module 02, IMSI-catcher technology in Module 03, authentication and encryption in Module 04, and rogue base stations in Module 05.

## 3. Technical Background

### 3.1 The basic service problem

A mobile network operator sells service to subscribers, not to radios. Every procedure — attaching to the network, establishing a bearer for data, placing a call, roaming onto a partner network, and billing — requires the network to answer the question: *which subscription is this?* The Subscriber Identity Module (SIM) in GSM, or the Universal SIM (USIM) application on a Universal Integrated Circuit Card (UICC) in UMTS, LTE, and 5G, stores the permanent identity and the secret material needed to prove possession of that identity.

Two identities must therefore be distinguished from the outset:

- **Subscription identity** — who is allowed to receive service. Examples: the IMSI in 2G/3G/4G and the Subscription Permanent Identifier (SUPI) in 5G. In 5G the SUPI is normally an IMSI; the SUPI is the general 5G term, and the IMSI is its most common form.
- **Equipment identity** — which physical device is requesting service. Example: the International Mobile Equipment Identity (IMEI). Equipment identity is legally and technically distinct from subscription identity, and conflating the two is a common analytical error.

### 3.2 Permanent versus temporary identities

Transmitting a permanent identity on every interaction would make subscribers trivially trackable by any passive observer and would waste signalling capacity. Cellular systems therefore allocate temporary identities that are meaningful only within a limited scope and lifetime:

- **Temporary Mobile Subscriber Identity (TMSI)** — allocated by the core network in GSM/UMTS (and retained in LTE work) to avoid repeated transmission of the IMSI.
- **Globally Unique Temporary Identifier (GUTI)** — the LTE Evolved Packet System (EPS) temporary identity, allocated by the Mobility Management Entity (MME).
- In 5G, temporary identities are likewise used after initial registration, including the 5G-GUTI.

Temporary identities reduce exposure only if they are allocated frequently, are not linkable to the permanent identity by an unauthorised party, and are used consistently. Module 02 examines how well those conditions hold in practice.

### 3.3 The bootstrap problem

Before a UE and network share an established security context, communication is necessarily unauthenticated or only weakly authenticated. The UE must select a cell, read its broadcast information, and attempt registration. The network, in turn, must learn which subscription is registering before it can run Authentication and Key Agreement (AKA) with that subscription's home network.

This ordering is the structural root of the IMSI-catcher problem:

1. The UE must announce, or be able to be prompted to reveal, an identifier so the network can find the correct subscriber record.
2. At that early stage, the UE has limited ability to verify that the entity soliciting the identifier is a legitimate network element.
3. In 2G GSM, the network was not authenticated by the UE at all (one-way authentication). In 3G, 4G, and 5G, mutual authentication was introduced, but its protection applies to the authentication exchange itself and to subsequent traffic — it does not retroactively conceal an identifier already disclosed during initial access.

5G addresses the third point directly: the SUPI is concealed as a Subscription Concealed Identifier (SUCI) when transmitted, using a public-key scheme anchored in the home network. Module 02 and Module 14 treat SUCI in depth. The key point for this lesson is historical and architectural: identity exposure in early generations was not an implementation bug. It followed from the specified procedure ordering and from the absence of network authentication in GSM.

## 4. Architecture and Internal Working

### 4.1 The actors

Five classes of actor participate in subscriber identification:

| Actor | Role in identification | Trust position |
| --- | --- | --- |
| UE with SIM/USIM | Holds the permanent identity and secret key; proves possession during AKA | Least trusted by the network until authenticated; must trust the network enough to identify itself |
| Base station (RAN) | First point of contact; relays identification and authentication signalling | Trusted by the core once connected over a secured interface; the radio link itself is exposed |
| Serving core network node (MSC, SGSN, MME, AMF) | Allocates temporary identities; requests authentication vectors from the home network | Trusted within the operator domain |
| Home network (HLR, HSS, UDM/AUSF) | Authoritative subscriber record; generates authentication vectors | Trusted; holds long-term secret keys |
| Visited network (in roaming) | Serves the subscriber on behalf of the home network | Trusted contractually; identity is disclosed across operator boundaries under roaming agreements |

### 4.2 Normal identification flow (conceptual)

At the level required for this lesson, normal operation proceeds as follows. Detailed per-generation procedures are taught in Modules 02 and 04.

1. The UE selects a suitable cell and reads broadcast system information, which identifies the operator and tracking or location area context.
2. The UE sends an initial registration or location-update request. If it holds a valid temporary identity accepted by the network, it uses that; otherwise the network requests the permanent identity. How that request is protected differs sharply by generation — unprotected IMSI in 2G/3G/4G initial access in defined circumstances, SUCI-concealed SUPI in 5G.
3. The serving node obtains authentication vectors from the home network and runs AKA with the UE.
4. On success, a security context is established (ciphering and integrity for signalling and, depending on generation and configuration, user-plane traffic), and a fresh temporary identity is allocated.
5. Subsequent procedures use the temporary identity and the security context.

The security-relevant insight is the position of steps 2–3 relative to step 4: identification precedes full mutual authentication. Every generation negotiates this tension differently, and the differences explain the historical record studied in Module 15.

### 4.3 Trust boundaries

A **trust boundary** is any point at which the trust assumptions change: a party that was unauthenticated becomes authenticated, traffic crosses from radio (physically exposed, anyone may listen or transmit subject to law and physics) to wired operator infrastructure, or data passes from one administrative domain to another. Cellular security failures frequently occur not because cryptography fails, but because a boundary is crossed with weaker assurance than the receiving party assumes.

The principal boundaries for identity research are:

1. **UE ↔ RAN (the air interface, Um in GSM / Uu in UMTS/LTE/5G).** Physically exposed. Historically the weakest boundary for subscriber identity.
2. **RAN internal boundaries** (for example BTS↔BSC, NodeB↔RNC, and in 5G the separation of centralised and distributed units). Traditionally trusted operator wiring; increasingly recognised as requiring protection, particularly with virtualised and Open RAN architectures (Module 14).
3. **RAN ↔ core** (Iub, Iu, S1, NG and successors). Assumed to be operator-controlled; real-world exposure depends on transport security, which is configuration-dependent.
4. **Within the core** (for example MME↔HSS over Diameter in LTE; AMF↔UDM/AUSF over service-based interfaces in 5G). Protected by network-domain security mechanisms whose strength varies by deployment.
5. **Inter-operator boundaries** (roaming, interconnect). Identity and signalling data cross administrative domains under roaming and interconnection agreements; assurance here is contractual as well as technical.

Section 5 visualises these boundaries. Section 9 maps them to threat models.

## 5. Architecture Diagram

The diagram below shows the principal actors and trust boundaries for subscriber identification, abstracted across generations. Generation-specific detail follows in Lesson 02.

```mermaid
flowchart LR
    subgraph UE["User Equipment (UE)"]
        SIM["SIM / USIM<br/>permanent identity + secret key"]
        ME["Mobile equipment<br/>IMEI"]
    end
    subgraph RAN["Radio Access Network (RAN) — exposed radio link"]
        BS["Base station<br/>BTS / NodeB / eNodeB / gNodeB"]
        CTRL["RAN controller<br/>BSC / RNC (2G/3G)"]
    end
    subgraph SERV["Serving core network"]
        SERVN["MSC / SGSN / MME / AMF<br/>temporary identity allocation"]
    end
    subgraph HOME["Home network"]
        HOMEN["HLR / HSS / UDM + AUSF<br/>subscriber record, auth vectors"]
    end
    UE -->|"Um / Uu — air interface<br/>TB-1: physically exposed"| BS
    BS --- CTRL
    CTRL -->|"RAN to core<br/>TB-3: operator transport"| SERVN
    SERVN -->|"core internal<br/>TB-4: network domain security"| HOMEN
    BS -.->|"rogue base station threat:<br/>false cell, same boundary"| ROGUE["Rogue base station<br/>(IMSI catcher) — threat model only"]
    ROGUE -.->|"induces UE identification<br/>before strong network authentication"| UE
```

*Figure 1 — Actors and trust boundaries (TB-1 to TB-4) for subscriber identification. TB-5 (inter-operator/roaming) is treated in Lesson 07.*

## 6. Cellular Technologies Involved

| Generation | System | Permanent identity | Temporary identity | Concealed identity | Network authentication of UE by network |
| --- | --- | --- | --- | --- | --- |
| 2G | GSM | IMSI | TMSI | None | UE authenticates network? **No** — GSM AKA is one-way (network authenticates UE only) |
| 3G | UMTS | IMSI | TMSI (PS: also P-TMSI) | None | Yes — UMTS AKA provides mutual authentication |
| 4G | LTE/EPS | IMSI | GUTI | None | Yes — EPS-AKA provides mutual authentication |
| 5G | 5GS (SA; NSA interworks with LTE) | SUPI (normally IMSI) | 5G-GUTI | SUCI | Yes — 5G AKA provides mutual authentication; SUPI concealed in transit |

Table 1 already explains most of the historical arc. The classic IMSI-catcher threat is primarily a 2G phenomenon, because GSM combines three properties: the IMSI can be elicited in cleartext during defined initial-access circumstances, the UE cannot authenticate the network, and ciphering can be absent or weak. LTE retained cleartext IMSI transmission in defined initial-access circumstances despite mutual authentication — a residual exposure demonstrated in published research (see Module 15, Lesson 03, on the record of LTE identity-protection research). 5G was the first generation to specify concealment of the permanent identity itself.

Two qualifications matter for rigorous research:

- **Interworking persists.** Multi-mode UE and networks that permit fallback to earlier generations re-import earlier assumptions. A 5G-capable device that camps on 2G is, for identity purposes, a 2G device. Policy frameworks such as network security configuration guidance and, in some markets, 2G/3G sunset decisions change this exposure over time; the researcher must always ask which generations are actually admitted.
- **Specification is not deployment.** SUCI protection, for example, depends on the home network provisioning the correct public key and the UE implementing concealment correctly. Claims about present-day exposure must distinguish standardised capability from implementation-dependent behaviour.

## 7. Protocols and Interfaces

At the level of this lesson, the relevant interfaces are those that carry identification before or during authentication:

- **Um (GSM) / Uu (UMTS, LTE, 5G)** — the air interface between UE and base station. Carries radio-resource control signalling, including the messages by which the network requests an identity and the UE answers. Security mode and ciphering on this interface are established as part of authentication procedures (Module 04).
- **Non-Access Stratum (NAS)** — the control-plane protocol between UE and core (MME in LTE; AMF in 5G). NAS carries registration, authentication, and security-mode procedures, including temporary-identity allocation in LTE/5G. NAS messages are integrity-protected after security activation, but the earliest registration messages cannot be.
- **RAN internal and RAN-to-core interfaces** — Iub/Iu (UMTS), S1 (LTE), NG (5G SA), and their GSM predecessors. These carry the relayed authentication and registration signalling across boundary TB-3.
- **Roaming and home-network interfaces** — Diameter-based interfaces in LTE (for example S6a toward the HSS) and service-based interfaces over HTTP/2 with TLS in 5G (for example Nudm, Nudr, Nrf). Protocol-level security analysis is the subject of Module 06.

The research pattern to retain is simple: *identification messages occur early; protection mechanisms activate later.* Everything in Modules 05, 08, and 10 follows from where, exactly, a given generation draws that line.

## 8. Authentication and Security Mechanisms

### 8.1 What authentication proves — and what it does not

Cellular AKA proves, in essence, that the UE possesses the long-term secret key shared with its home network, and (from 3G onward) that the network side can present authentication material consistent with that home network. AKA establishes keys for ciphering and integrity protection.

AKA does **not**, by itself:

- conceal identifiers sent before AKA completes;
- guarantee that the cell the UE camped on is operated by the claimed network (cell broadcast information is unauthenticated in the generations under study);
- protect traffic if later procedures permit downgrade to weaker modes, or if ciphering is configured off or negotiated down.

This is why identity privacy and authentication strength are separate research questions. A system can have sound mutual authentication and still leak a permanent identifier during initial access. LTE is the canonical example; 5G SUCI is the canonical fix.

### 8.2 Generation summary (detail in Module 04)

- **GSM:** challenge–response with a shared secret key Ki on the SIM; one-way authentication; cipher A5 family. No network authentication; no integrity protection historically.
- **UMTS:** UMTS AKA with mutual authentication using sequence numbers and authentication tokens; integrity protection introduced.
- **LTE (EPS-AKA):** mutual authentication retained; NAS and RRC security contexts separated; cleartext IMSI still possible at initial attach in defined circumstances.
- **5G:** 5G AKA (and EAP-AKA′), home-network-controlled authentication, SUPI concealment via SUCI, separation of access and mobility management security.

## 9. Attack Surface Analysis

The *attack surface* for identity exposure consists of every point at which a permanent or linkable temporary identifier is transmitted, requested, or can be inferred before adequate protection exists. For this module, four surfaces are established:

1. **Initial access on the air interface (TB-1).** The UE must identify itself to an unauthenticated or partially authenticated cell. This is the surface an IMSI catcher acts on.
2. **Temporary-identity allocation and paging.** If a network pages a UE by permanent identity, or if temporary identities are reallocated infrequently or predictably, passive observers can link sessions (Module 02, Module 09).
3. **Radio-environment manipulation.** Because cell selection prefers suitable cells under defined rules, a stronger or apparently preferable false cell can attract UE. Treated here as a threat-model concept only; Module 05 grades the documented evidence.
4. **Interworking and fallback.** Downgrade to a generation with weaker identity protection re-opens surfaces 1–2. Whether a given network and device permit this is deployment-dependent and must be verified, not assumed.

Surfaces at TB-3 and TB-4 (transport and core signalling) are real attack surfaces for infrastructure compromise, but they are not the IMSI-catcher surface, which is specifically a RAN/air-interface phenomenon. Conflating the two is a frequent source of exaggerated claims in popular writing.

## 10. Threat Model

A threat model states the adversary, the asset, the assumptions, and the boundaries crossed. For identity exposure at TB-1, the canonical model used throughout this course is:

- **Asset:** the subscriber's permanent identity (IMSI/SUPI) and its linkability to a person, device, location, and time. Secondary assets: temporary-identity-to-permanent-identity mappings, and protection of subsequent signalling and traffic.
- **Adversary classes:** (a) a passive radio observer who only listens; (b) an active rogue-base-station operator who presents a false cell and elicits responses, without valid core-network credentials; (c) an operator-side or roaming insider with legitimate network access — a different threat requiring different controls, included for completeness but not the IMSI-catcher subject.
- **Assumptions under test:** whether the UE can be made to transmit its permanent identity to an unauthenticated cell; whether temporary identities resist linkage; whether mutual authentication and ciphering raise the cost of active attacks; and whether fallback paths undermine stronger generations.
- **Out of scope for this course:** any procedure for operating adversary class (b) against live networks. The model is used to direct defensive analysis and detection research (Modules 05, 08, 10).

Adversary class (a) deserves emphasis because it is often neglected: passive collection of identifiers transmitted in the clear requires no transmission at all, is difficult to detect, and is precisely what SUCI was designed to defeat for the permanent identity. A complete privacy assessment must consider both classes.

## 11. Documented Vulnerabilities and Research

Claims in this field are frequently overstated in secondary sources. This lesson states only the well-established record, at the level of scientific consensus, with full treatment reserved for Module 15:

- **GSM (standardised weakness, experimentally demonstrated repeatedly):** one-way authentication, cleartext IMSI transmission in defined circumstances, and weak/absent ciphering options are properties of the GSM specifications (3GPP TS 33.102 series heritage; GSM security architecture). Academic and civil-society research over two decades has demonstrated identity elicitation and passive collection against GSM under laboratory and field conditions. This is the best-documented IMSI-catcher surface.
- **UMTS:** mutual authentication closed the unauthenticated-network problem as specified, but the IMSI could still be requested in cleartext when no valid TMSI was available, and fallback to GSM remained possible depending on deployment. Research findings here are deployment- and configuration-sensitive; blanket claims in either direction should be treated with suspicion.
- **LTE:** EPS-AKA provides mutual authentication, yet published research beginning in the mid-2010s demonstrated that LTE networks could be induced — by a false base station in laboratory settings — to request the cleartext IMSI, because the initial attach procedure permits identity disclosure before security activation, and temporary-identity mechanisms had practical limitations. Follow-on research examined mitigations and, in 5G, identity concealment. Module 15, Lesson 03 reviews this record with full citations; no new claims are introduced there beyond verifiable publications.
- **5G:** SUCI concealment removes cleartext SUPI transmission as specified. Residual research questions concern implementation correctness (key provisioning, null-scheme fallback, downgrade via interworking), traffic-analysis resistance, and the privacy of temporary identities — not cleartext SUPI elicitation as specified. Any claim that 5G SUPI is trivially elicitable in cleartext should be required to present specification-level or peer-reviewed evidence.

**Evidence grading used in this course:** *standardised* (in the current 3GPP/ETSI specification), *implementation-dependent* (varies by vendor, configuration, or market), *experimentally demonstrated* (published research with reproducible method), *documented incident* (corroborated public record), *hypothetical* (plausible but unverified). Section 13 applies this grading; Module 08, Lesson 05 formalises it.

## 12. Offensive Security Research Perspective

From a researcher's standpoint, no offensive experiment on this surface is described in this course. The professional perspective taught here is analytical:

- Identify the exact specification procedure that permits identity disclosure (message, ordering, and conditions), in the applicable 3GPP TS.
- Determine which generations, configurations, and device behaviours of interest admit that procedure, using published conformance and interoperability information — not live-network probing.
- State the adversary class and prerequisites abstractly (for example: "requires the UE to camp on a false cell under conditions X"), so defenders can reason about detection and mitigation.
- Grade the evidence and state limitations explicitly. A laboratory demonstration against a software-defined radio testbed in an isolated environment is evidence of protocol behaviour; extrapolation to operational networks requires separate justification.

Researchers who require practical validation work only in authorised, isolated laboratory environments with test subscriptions and appropriate spectrum and legal clearances (Modules 07, 12). This course neither provides nor substitutes for that authorisation.

## 13. Defensive Security Analysis

Defences operate at four layers, each covered later in the course:

1. **Specification-layer defences:** mutual authentication (3G onward); SUCI permanent-identity concealment (5G); temporary-identity discipline; integrity protection of NAS signalling. These are the strongest defences because they remove the surface rather than policing it.
2. **Network-configuration defences:** restricting or disabling legacy fallback paths where lawful and operationally feasible; correct SUCI key provisioning; requiring encryption; careful temporary-identity allocation policy. Effectiveness is market- and regulator-dependent — 2G/3G sunset programmes materially change exposure.
3. **Device-layer defences:** modem and baseband policy on acceptable generations and ciphering, and operating-system controls. Capabilities vary widely; researchers must assess per device class rather than in the abstract.
4. **Detection-layer defences:** observation of anomalous cell characteristics, registration behaviour, and downgrade indicators, with calibrated confidence and explicit false-positive/false-negative analysis (Module 10). Detection complements, and never substitutes for, layers 1–2.

The defensive priority taught throughout this course is: *remove the surface by specification and configuration; then detect residual anomalies; never rely on a single indicator.*

## 14. Detection and Mitigation

Detection of rogue-base-station activity is a research discipline in its own right (Module 10). At foundation level, the learner should retain three principles:

1. **No single observation is conclusive.** A changed cell identifier, a stronger signal, or a registration event can each have many legitimate causes (network optimisation, maintenance, new sites, load balancing, band refarming). Confidence requires corroboration across independent indicators and, ideally, operator-side records.
2. **Passive and active adversaries differ.** Passive cleartext collection (class (a)) produces no transmission to detect; it is defeated by concealment and temporary-identity discipline, not by detection. Active false cells (class (b)) produce observable radio behaviour and are the proper subject of detection research.
3. **Mitigation outranks detection.** Where 5G SUCI is correctly deployed and legacy fallback is controlled, the classic identity-elicitation surface is largely closed by design. Detection effort should then focus on downgrade attempts, temporary-identity linkage, and infrastructure anomalies.

## 15. Research Exercise

Using only published specifications and the references in Section 22 (no equipment, no transmissions, no live networks):

1. For two generations of your choice (suggested: GSM and LTE), open the applicable 3GPP security-architecture specification and locate (a) the authentication procedure and whether it is mutual, and (b) the circumstances under which the network requests the permanent identity. Record the specification, clause, and release for each finding.
2. Complete a table with columns: Generation | Permanent identity transmitted in cleartext before security activation? (Yes / No / Conditional) | Specification basis | Evidence grade. Justify each cell with a clause reference.
3. Write one paragraph stating, for each generation, which trust boundary (TB-1 to TB-5) the identity disclosure crosses and what assumption fails.
4. Identify one claim about IMSI catchers from a non-technical source and restate it in evidence-graded form, noting what verification would require.

## 16. Example Scenarios

All scenarios are synthetic and use a fictional operator, **Operator Fictional-01**, and a fictional subscriber, **Subscriber S-1001**, whose synthetic IMSI is `000000000000000` (illustrative only; not a valid allocated range). Equipment is fictional device **D-2001**.

### Scenario A — Legitimate initial registration (normal operation)

Subscriber S-1001's device D-2001 powers on in Operator Fictional-01's 5G SA coverage. It selects a suitable cell, reads broadcast information identifying the fictional operator, and begins registration. Because it holds no accepted temporary identity with this network, it transmits a SUCI derived from its SUPI — not the SUPI itself. The serving Access and Mobility Management Function (AMF) routes the concealment resolution to the home network's Unified Data Management (UDM) function, authentication succeeds mutually, a security context is activated, and a 5G-GUTI is allocated. **Lesson:** identification occurred, but the permanent identity was not exposed on the air interface. Evidence grade: standardised behaviour, subject to correct provisioning (Module 14).

### Scenario B — Temporary identity in routine use

Later, D-2001 performs a registration update within the same network. It presents its 5G-GUTI. Operator Fictional-01's core maps the temporary identity to Subscriber S-1001 internally. A passive observer sees only the temporary identity for that session. **Lesson:** temporary identities limit linkability only if allocation, lifetime, and paging behaviour are disciplined; Module 02 examines the failure modes.

### Scenario C — Legacy exposure (historical, GSM conditions)

Under historical GSM conditions (presented for analysis only), a device with no valid TMSI, upon network request during location updating, would transmit its IMSI. The fictional network element requesting it cannot be authenticated by the UE, because GSM specifies one-way authentication. **Lesson:** the disclosure follows from specified procedure ordering plus absent network authentication — an architectural property, not a coding error. This is the condition the IMSI-catcher threat model (Section 10) assumes for adversary class (b).

### Scenario D — Analyst's evidence grading

An analyst reads a claim: "5G phones broadcast their SUPI in cleartext to any nearby false base station." Applying Section 11: as specified, this is **contradicted** — 5G requires SUCI concealment. The claim could only be sustained as an implementation-dependent finding (for example, mis-provisioned home-network public key or permitted null concealment in a specific deployment), which would require deployment-specific evidence. The analyst records the claim as *unverified/hypothetical as stated* and lists what evidence would change the grade.

## 17. Important Terminology

| Term | Definition (first-use sense in this course) |
| --- | --- |
| AKA | Authentication and Key Agreement — challenge–response procedure proving possession of a shared secret and deriving session keys |
| AMF | Access and Mobility Management Function — 5G core function handling registration and mobility |
| EPS | Evolved Packet System — the LTE system (4G) |
| GUTI | Globally Unique Temporary Identifier — LTE/5G temporary subscriber identity |
| IMEI | International Mobile Equipment Identity — equipment identifier, distinct from subscription identity |
| IMSI | International Mobile Subscriber Identity — permanent subscription identifier in 2G/3G/4G; the usual form of the 5G SUPI |
| MME / HSS | Mobility Management Entity / Home Subscriber Server — LTE serving and home core functions |
| NAS | Non-Access Stratum — control-plane protocol between UE and core |
| RAN | Radio Access Network — base stations and controllers providing radio access |
| SUCI | Subscription Concealed Identifier — 5G concealed form of the SUPI |
| SUPI | Subscription Permanent Identifier — 5G permanent subscription identifier (normally an IMSI) |
| TMSI | Temporary Mobile Subscriber Identity — GSM/UMTS temporary identity |
| UDM / AUSF | Unified Data Management / Authentication Server Function — 5G home-network functions |
| UE | User Equipment — handset, module, or other cellular device |
| Trust boundary | Point where trust assumptions change (authentication state, physical exposure, or administrative domain) |

## 18. Technical Interview Questions

1. Why must a cellular network learn a subscriber's identity before authentication can complete, and why does that ordering matter for privacy?
2. Distinguish IMSI, SUPI, SUCI, TMSI, GUTI, and IMEI by purpose and by generation. Which of these is an equipment identity, and why must it not be conflated with subscription identity?
3. GSM authentication is one-way. State precisely what the UE can and cannot conclude about the network in GSM, and how UMTS changed this.
4. LTE has mutual authentication, yet cleartext IMSI exposure at initial attach was demonstrated in published research. Reconcile these two facts.
5. Name the five trust boundaries for subscriber identification and give one concrete risk at each.
6. A colleague claims a single signal-strength anomaly "proves" an IMSI catcher is present. Give three legitimate explanations and state what corroboration a professional conclusion requires.
7. What evidence would be required to grade a claim about 5G SUPI exposure as experimentally demonstrated rather than hypothetical?

## 19. Knowledge Assessment

**Short answers (1–2 sentences each):**

1. Why do cellular systems use temporary identities at all?
2. Which generation first specified concealment of the permanent identity, and by what mechanism?
3. At which trust boundary does an IMSI catcher act, and which adversary class does it belong to in Section 10's model?
4. Name the four defensive layers from Section 13 in priority order.

**Applied:**

5. For Scenario C, identify the specification-level properties that make disclosure possible. Why is "the implementation was buggy" the wrong diagnosis?
6. An operator correctly deploys SUCI but permits unrestricted fallback to GSM. Using TB-1 and Section 9, surface 4, explain the residual exposure in one paragraph.

**Answer-key outline (Section 19):** (1) Reduce tracking/broadcast cost of the permanent identity; linkability only within scope/lifetime. (2) 5G, via SUCI. (3) TB-1 (UE↔RAN air interface); active rogue-base-station class (b). (4) Specification, configuration, device policy, detection. (5) Ordering: identity needed before security context; absent UE-side network authentication in GSM; cleartext disclosure permitted in defined circumstances. (6) Fallback re-imports GSM assumptions; SUCI protection applies only while camped on 5G.

## 20. Summary

Cellular identity exposure is an architectural subject before it is an exploitation subject. Networks must identify subscribers before full mutual authentication is possible; early generations disclosed the permanent identity on the exposed air interface, with GSM additionally lacking network authentication. Mutual authentication from 3G onward protected the authentication exchange and subsequent traffic but did not, by itself, conceal initial-access identity disclosure in LTE. 5G SUCI closed the cleartext permanent-identity surface as specified, leaving implementation correctness, fallback policy, and temporary-identity discipline as the live research questions. Every subsequent module in this course examines one link in that chain, grading each claim by evidence quality and confining all practical work to authorised, isolated, synthetic environments.

## 21. Research References

Primary specification references are given with document number and title; consult the current release in the 3GPP specification archive for clause-level citation. Publication/research references to well-known public records are cited by title and venue; the learner must verify exact bibliographic details against the publisher record before academic use (see `REFERENCES.md` consolidation policy in `COURSE-ROADMAP.md`).

**Standards and technical specifications**

1. 3GPP TS 23.501, *System architecture for the 5G System (5GS)* — 5G system architecture, network functions, and interfaces. Specification index: https://www.3gpp.org/ftp/Specs/html-info/23501.htm
2. 3GPP TS 33.501, *Security architecture and procedures for 5G System* — 5G AKA, SUPI/SUCI handling, security contexts. Specification index: https://www.3gpp.org/ftp/Specs/html-info/33501.htm
3. 3GPP TS 23.003, *Numbering, addressing and identification* — IMSI/SUPI structure, Mobile Network Code, temporary identities. Specification index: https://www.3gpp.org/ftp/Specs/html-info/23003.htm
4. 3GPP TS 33.401, *3GPP System Architecture Evolution (SAE); Security architecture* — EPS-AKA and LTE security architecture. Specification index: https://www.3gpp.org/ftp/Specs/html-info/33401.htm
5. 3GPP TS 33.102, *3G security; Security architecture* — UMTS security architecture and mutual authentication background. Specification index: https://www.3gpp.org/ftp/Specs/html-info/33102.htm

**Research context (verify bibliographic details at source; full review in Module 15)**

6. Published academic research on LTE subscriber-identity exposure and false-base-station elicitation of the IMSI (mid-2010s onward) — reviewed with full citations in Module 15, Lesson 03. No finding from that literature is relied upon beyond the consensus summary in Section 11 of this lesson.
7. GSMA security guidance and 3GPP security-architecture documentation on 5G identity privacy (SUCI) — see `REFERENCES.md` when consolidated; specification basis is TS 33.501 (reference 2 above).

---

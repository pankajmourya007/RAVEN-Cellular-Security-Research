# 5G-RAVEN Glossary

This glossary defines terms as they are used in the 5G-RAVEN research course. Definitions follow 3GPP terminology where a 3GPP term exists; the "Use in research" note records how 5G-RAVEN applies the term in an assessment claim. A definition is not a security claim: it does not establish that a mechanism is correctly implemented in any product or deployment.

## A

**5G Authentication and Key Agreement (5G AKA).** The primary authentication procedure between User Equipment (UE) and the home network, defined in 3GPP TS 33.501. *Use in research:* distinguish the procedure's specified security goals from results obtained under particular formal-analysis assumptions.

**Access and Mobility Management Function (AMF).** Core network function that terminates Non-Access Stratum (NAS) mobility signaling, manages registration and reachability, and relays session-management signaling. *Use in research:* the AMF is the decision point for registration outcomes; a registration record does not by itself prove packet forwarding.

**Access Stratum.** The radio-access layers (physical, Medium Access Control, Radio Link Control, Packet Data Convergence Protocol, and Radio Resource Control) between UE and gNodeB. *Use in research:* access-stratum security terminates at the gNB and is distinct from NAS security, which terminates at the AMF.

**Authentication Server Function (AUSF).** Core function that serves the home network in primary authentication, obtaining authentication data from the Unified Data Management (UDM). *Use in research:* cite the AUSF only where authentication material or its handling is actually under review.

**Authentication vector.** A set of authentication parameters generated for primary authentication, including challenge material and derived key material as specified for the method in use. *Use in research:* never reproduce real authentication material; synthetic vectors belong in offline teaching material only.

**Authorization.** A decision that an authenticated party may perform a specific operation on a specific resource. *Use in research:* authorization is operation-specific; discovery of a service is not authorization to invoke its operations.

## C

**Common Vulnerabilities and Exposures (CVE).** A publicly assigned identifier for a disclosed vulnerability, maintained in the CVE Program. *Use in research:* a CVE identifier must be verified against the CVE record and the vendor advisory before use; 5G-RAVEN does not invent CVE identifiers.

**Common Vulnerability Scoring System (CVSS).** A scoring framework (currently CVSS v4.0) for expressing vulnerability severity characteristics. *Use in research:* a CVSS score is an assessment input, not proof of exploitability in a given deployment; record the vector and version with any score.

**Common Weakness Enumeration (CWE).** A community-maintained list of software and hardware weakness types. *Use in research:* CWE identifiers describe weakness classes; they do not identify a specific vulnerable product version.

**Control plane.** Signaling and management functions that establish, modify and release connectivity. *Use in research:* control-plane compromise and user-plane compromise are different findings with different evidence.

**Correlation.** Linking records about the same procedure or event across sources under stated assumptions about identifiers, time and provenance. *Use in research:* state the correlation keys and their limits; unlinked exports support only unlinked conclusions.

## D

**Diameter.** An authentication, authorization and accounting protocol used in legacy and interworking contexts, specified by the Internet Engineering Task Force (IETF) in RFC 6733 and related documents. *Use in research:* Diameter appears mainly at interworking and roaming boundaries in a 5G context; do not treat it as the 5G Service-Based Interface (SBI) protocol.

## E

**EAP-AKA'.** An Extensible Authentication Protocol method derived from AKA for specific access types, defined in RFC 5448. *Use in research:* treat EAP-AKA' as a distinct method from 5G AKA, with its own key derivation and scope.

**Evidence grading.** Classification of a claim by the strength and provenance of its support: confirmed vulnerability, vendor-reported vulnerability, academically demonstrated result, independently reproduced issue, potential weakness, theoretical attack, or unverified claim. *Use in research:* every substantive claim in a lesson carries one of these labels explicitly or by context.

## F

**Fictional operator.** An invented network operator (for example, Alder Mobile or Northstar Mobile) used in synthetic scenarios. *Use in research:* fictional operators prevent confusion with real deployments and must never be presented as real evidence.

## G

**gNodeB (gNB).** The 5G radio base station. *Use in research:* the gNB terminates radio-access security and RRC, and forwards NAS signaling transparently toward the AMF over N2.

**5G-GUTI (5G Globally Unique Temporary Identifier).** A temporary subscriber identifier assigned by the serving network to reduce permanent-identifier exposure. *Use in research:* temporary identifiers protect against passive permanent-identifier collection only within their assignment and reuse rules; see TS 33.501.

**GSMA.** The GSM Association, which publishes operator security guidelines including the FS-series documents. *Use in research:* cite GSMA documents by document number and version; they are industry guidance, not 3GPP normative text.

## H

**Home network.** The operator network that holds the subscriber's subscription and credentials, as distinct from a visited network. *Use in research:* roaming analysis must state which network makes each security decision.

**Home Network Public Key.** The configured public key used by a UE to conceal the Subscription Permanent Identifier (SUPI) into a Subscription Concealed Identifier (SUCI). *Use in research:* SUCI protection depends on correct provisioning and algorithm selection; absence or null-scheme configuration changes the privacy analysis.

**HTTP/2.** A binary-framed application protocol (IETF RFC 9113) used as the transport for most 5G SBIs. *Use in research:* HTTP/2 provides transport framing, not application authorization; see TS 29.500 for 5G SBI realization.

## I

**Identity privacy.** Protection of subscriber identifiers against unauthorized observation or linkage. *Use in research:* distinguish concealment of the permanent identifier from unlinkability across procedures; SUCI addresses the former, and temporary identifiers address the latter only partially.

**International Mobile Equipment Identity (IMEI) / Permanent Equipment Identifier (PEI).** Equipment identifiers for the device. *Use in research:* equipment identifiers identify devices, not subscribers; do not conflate PEI exposure with SUPI exposure.

**International Mobile Subscriber Identity (IMSI).** The legacy permanent subscriber identifier, carried within the SUPI in 3GPP access. *Use in research:* "IMSI catcher" is a legacy term; in 5G the relevant analysis concerns SUPI/SUCI handling and the conditions under which permanent identifiers are exposed.

**Internet Protocol Multimedia Subsystem (IMS).** The subsystem providing IP-based voice and multimedia services, using Session Initiation Protocol (SIP). *Use in research:* IMS registration and SIP signaling are separate evidence sources from NAS registration.

## J

**JSON Web Token (JWT).** A compact, signed token format (IETF RFC 7519) used, among other purposes, for SBI access tokens under the OAuth 2.0 framework profile in TS 33.501. *Use in research:* a token proves claims issued for a stated scope and validity window; it does not prove producer-side authorization policy was applied.

## K

**Key derivation.** Generation of session keys from long-term credentials and procedure-specific inputs. *Use in research:* name the procedure and specification clause before claiming which keys protect which layer.

## M

**Managed service / management plane.** Operational systems used to configure, monitor and administer network functions. *Use in research:* management-plane exposure is a distinct attack surface from service interfaces and requires its own scope and authorization.

**Mutual Transport Layer Security (mTLS).** TLS in which both peers present certificates. *Use in research:* mTLS authenticates transport peers; it does not by itself authorize a specific service operation.

## N

**Network Entity / Network Function (NF).** A logical processing element of the 5G System (for example AMF, SMF, UPF). *Use in research:* "network function" names a logical role; physical deployment, vendor and version are separate facts requiring separate evidence.

**Network Exposure Function (NEF).** Core function that exposes capabilities to external application functions under controlled conditions. *Use in research:* NEF analysis centers on northbound authorization and exposure policy.

**Network Repository Function (NRF).** Core function providing NF registration, discovery and capability exchange for the SBA. *Use in research:* discovery returns profiles; the producer enforces operation-level authorization.

**Network Slice Selection Function (NSSF).** Core function supporting slice selection and guidance. *Use in research:* slicing claims require evidence about selection, isolation and per-slice policy, not merely the presence of slice identifiers.

**Non-Access Stratum (NAS).** The signaling protocol between UE and AMF for mobility and session management. *Use in research:* NAS security context is established and terminated at the AMF; specify procedure and context state before claiming integrity protection should have applied.

**Non-Standalone (NSA).** A 5G deployment anchored on a Long Term Evolution (LTE) core with 5G radio added. *Use in research:* NSA security analysis must include the LTE anchor and its authentication and key-derivation properties.

**NGAP.** Next Generation Application Protocol, carried on N2 between gNB and AMF (TS 38.413). *Use in research:* an NGAP transport acknowledgment and a NAS outcome answer different questions.

## O

**OAuth 2.0.** An authorization framework (IETF RFC 6749) profiled for SBI access tokens in TS 33.501. *Use in research:* record issuer, scope, audience and validity claims when assessing token-based authorization design.

**Observation.** A recorded fact about supplied evidence. *Use in research:* an observation is not yet a finding; a finding interprets evidence against a requirement or risk.

## P

**Packet Forwarding Control Protocol (PFCP).** The protocol between SMF and UPF on N4 (TS 29.244). *Use in research:* PFCP evidence concerns rule installation; distinguish session decision, rule acknowledgment and actual forwarded traffic.

**Permanent Equipment Identifier (PEI).** See IMEI entry.

**Policy Control Function (PCF).** Core function providing unified policy framework services. *Use in research:* PCF findings concern policy decisions and their enforcement points, which may be distinct functions.

**Protocol Data Unit (PDU) session.** An association between UE and a data network established through the core. *Use in research:* registration success and PDU session success are separate outcomes requiring separate evidence.

## R

**Radio Resource Control (RRC).** The access-stratum protocol between UE and gNB for radio-resource configuration. *Use in research:* RRC security terminates at the gNB; do not attribute AMF decisions to RRC evidence.

**Red team assessment.** An authorized assessment structured around an adversary objective, evaluating people, process and technology within agreed boundaries. *Use in research:* the label does not prescribe a universal method and implies no permission beyond the written scope.

**Registration.** The procedure by which a UE establishes mobility-management state with the serving network (TS 23.501 clause 5.6). *Use in research:* state the registration type and whether fresh primary authentication occurred.

**Roaming.** Service delivery to a subscriber of one operator through another operator's network under an inter-operator agreement. *Use in research:* identify home-network and visited-network decision points separately, consistent with TS 33.501 roaming security architecture.

**Rules of engagement (RoE).** The written agreement defining permitted activity, boundaries, communications, data handling and stop conditions. *Use in research:* conceptual understanding of an attack surface is not authorization to test it.

## S

**Security context.** The state (selected algorithms, keys, counters and related parameters) used to protect communication for a procedure or association. *Use in research:* claims about encryption or integrity require the context state for the specific procedure and message.

**Service-Based Architecture (SBA).** The architecture in which core functions expose services over SBIs. *Use in research:* separate service discovery, transport authentication and operation authorization in every SBA claim.

**Service-Based Interface (SBI).** An interface between network functions using the SBA realization (principally HTTP/2 with JSON payloads, optionally protected by TLS/OAuth 2.0). *Use in research:* cite the specific service operation and specification clause; "the SBI" is not a single interface.

**Session Management Function (SMF).** Core function managing PDU sessions and selecting and controlling the UPF. *Use in research:* SMF session decisions and UPF forwarding outcomes are distinct evidence items.

**Session Initiation Protocol (SIP).** The signaling protocol for IMS sessions (IETF RFC 3261). *Use in research:* SIP evidence concerns IMS services; it does not establish NAS registration state.

**Standalone (SA).** A 5G deployment with a 5G Core and 5G radio without an LTE anchor. *Use in research:* state SA or NSA explicitly; authentication, key hierarchy and trust boundaries differ.

**Subscription Concealed Identifier (SUCI).** The privacy-protected form of the SUPI, concealed with the home network public key using a specified scheme. *Use in research:* SUCI analysis must record the provisioning state and scheme; a null scheme provides no concealment.

**Subscription Permanent Identifier (SUPI).** The permanent subscriber identifier; in 3GPP access it takes the form of the IMSI. *Use in research:* SUPI exposure claims require evidence about the specific procedure and configuration, not general statements about 5G.

**Synthetic data.** Invented data created for teaching or offline analysis, using fictional operators and reserved identifiers. *Use in research:* synthetic records support method training; they are not evidence about any real network.

## T

**Threat model.** A structured description of assets, adversaries, capabilities, assumptions and security properties under analysis. *Use in research:* a threat-model entry identifies a surface and preconditions; it does not establish exploitability.

**Trust boundary.** A transition where one party relies on another party's identity, data or decisions. *Use in research:* name the relying party, the relied-upon party and the decision being trusted.

**Unified Data Management (UDM).** Core function managing subscription data and generating authentication material for the AUSF. *Use in research:* UDM/UDR findings concern data governance and authentication-data handling; minimize subscriber data in any export used for analysis.

**Unified Data Repository (UDR).** The structured data store used by front-end functions such as the UDM. *Use in research:* distinguish the front-end function from the repository when assigning findings.

**Upf / User Plane Function (UPF).** Core function forwarding user-plane traffic according to rules installed by the SMF, over N3/N6/N9 reference points. *Use in research:* absence of UPF evidence means the forwarding outcome is unknown, not that traffic was dropped.

**User Equipment (UE).** The subscriber device and its Universal Integrated Circuit Card (UICC)/USIM. *Use in research:* UE observations (device logs, modem traces) are one evidence source with their own coverage limits.

**Universal Subscriber Identity Module (USIM).** The application on the UICC holding subscriber credentials for 3GPP access. *Use in research:* USIM-based primary authentication assumes protected credential storage on the card; state the assumption when relying on it.

## V

**Vulnerability.** A weakness in a specified product, version or configuration that has been confirmed by a vendor, a CVE record, reproduced research, or an authorized assessment finding. *Use in research:* an unconfirmed design concern is a potential weakness or theoretical attack, not a vulnerability; do not assign CVE identifiers or CVSS scores to synthetic scenarios.

## Sources for definitions

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*, Release 17, v17.10.0.
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*, Release 17, v17.12.0.
- 3GPP TS 29.500, *Technical Realization of Service Based Architecture; Stage 3*.
- IETF RFC 6749 (OAuth 2.0), RFC 7519 (JWT), RFC 9113 (HTTP/2), RFC 3261 (SIP), RFC 6733 (Diameter).

Pinned specification documents are recorded with links in [REFERENCES.md](REFERENCES.md).

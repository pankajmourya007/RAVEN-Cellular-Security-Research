# Lesson 05: 5G SBA, API, and Transport Security

## 1. Learning Objectives

Learners will explain security boundaries in the 5G Service-Based Architecture (SBA), distinguish discovery, authentication, and authorization, identify API and transport protections, and conduct a safe offline security review using synthetic configuration records.

## 2. Introduction

5G Core network functions communicate through service-based interfaces (SBIs), commonly using HTTP/2 APIs. This flexibility makes identity, authorization, transport protection, API governance, and service resilience central security concerns. A reachable service or successful discovery does not imply authorization. This lesson builds on the course's SBA and HTTP/2 fundamentals and focuses on defensive implementation and operational assurance. All exercises use synthetic records and do not contact live systems.

## 3. Technical Explanation

SBA producers expose defined services and consumers invoke permitted operations. The Network Repository Function (NRF) supports registration and discovery, but discovery is separate from authentication and authorization. A secure interaction validates the network-function identity, protects transport according to the applicable 3GPP profile, and enforces consumer, service, operation, and resource-level permissions.

Transport security relies on correctly managed trust anchors, certificates, private keys, protocol configuration, and renewal/revocation processes. Mutual authentication may be used according to the relevant 3GPP security profile and deployment. OAuth 2.0-based mechanisms and access tokens are used in specified 5GC security procedures; token issuer, audience, scope, validity, and handling must be validated as prescribed. Do not treat generic web API defaults as a substitute for 3GPP requirements.

API security also includes schema and content validation, request-size and timeout limits, safe error handling, version compatibility, and protection from resource exhaustion. Proxies and service meshes can support policy enforcement but add trust and configuration boundaries of their own. Logging should capture useful security events while minimizing subscriber, authentication, and session data.

## 4. Internal Working

An NF registers an authorized profile, and a consumer discovers a suitable producer through the NRF. The consumer establishes a protected connection and validates the peer using the configured trust model. The producer independently checks the consumer identity and the authority represented by the request context or token, then validates the requested operation and payload. The producer applies rate and resource limits and returns a controlled response. Monitoring correlates identity, service, decision, and outcome while redacting sensitive values. Certificate, token, API, and policy changes are versioned, reviewed, and tested in an isolated environment before deployment.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as NF Consumer (synthetic)
  participant N as NRF
  participant T as Protected transport / peer validation
  participant P as NF Producer API
  participant L as Minimized audit service
  C->>N: Discover required service
  N-->>C: Producer profile (not authorization)
  C->>T: Establish protected connection
  T-->>C: Validated peer identity
  C->>P: Request with applicable authorization context
  P->>P: Check identity, scope, operation, schema, limits
  P-->>C: Permit or deny with bounded response
  P->>L: Record redacted security outcome
  Note over C,P: Discovery, authentication, and authorization are separate
```

## 6. Protocols Involved

5GC SBA architecture and procedures are specified in 3GPP TS 23.501 and TS 23.502. TS 33.501 defines the 5GS security architecture and procedures. TS 29.500 covers SBA technical realization, while TS 29.510 covers NRF services. HTTP/2 is specified by IETF RFC 9113; TLS 1.3 is specified by RFC 8446. Relevant OAuth 2.0 token usage and profiles must be interpreted in the applicable 3GPP specifications and release. Validate current versions and operator-specific deployment requirements.

## 7. Hardware Involved

SBA functions may run on dedicated servers, virtual machines, or container platforms. Supporting infrastructure may include secure key stores, hardware security modules, load balancers, service proxies, firewalls, and trusted management systems. These components do not replace correct identity, authorization, segmentation, secure boot/patching, and administrative controls. Training requires no telecom hardware.

## 8. Software and Tools

Use configuration and certificate inventory tools, API schema validators, policy reviews, and synthetic log analysis in an isolated environment. A local mock service may be used only when bound to localhost or a private host-only network, with disposable synthetic credentials. Never test against operator endpoints or use production tokens, private keys, certificates, or subscriber data. Protect configuration exports and redacted logs as sensitive operational artifacts.

## 9. Real-World Applications

These controls protect communication among core functions, support controlled service discovery, reduce lateral movement after a component compromise, and improve change assurance. Consistent certificate and authorization lifecycle management also reduces outages caused by expiry or mismatched trust configuration. Privacy-aware audit records support detection and incident response without creating unnecessary subscriber-data stores.

## 10. Security Risks

Risks include weak or mis-scoped NF identity, overbroad authorization, stale or incorrectly validated tokens, compromised private keys, expired certificates, unintended trust between domains, exposed SBI endpoints, schema/parser differences, excessive resource use, and sensitive information in errors or logs. Misconfigured proxies may bypass policy or create inconsistent identity context. Overly restrictive or incorrect changes can also interrupt essential services.

## 11. Detection and Defense

Restrict SBI reachability to intended peers and zones. Validate certificates, trust anchors, peer identities, token properties, and operation-level authorization according to the applicable 3GPP profile. Protect and rotate keys; monitor certificate expiry and revocation; constrain NRF registration and discovery; validate schemas; and apply request limits, timeouts, and safe error handling. Record policy decisions, identity references, service operations, and outcomes with sensitive values redacted. Detect unexpected consumers, discovery changes, authorization denials, certificate errors, unusual request rates, and configuration drift. Review service-mesh and proxy policies as part of the end-to-end trust boundary.

## 12. Practical Lab

**Objective:** Perform a paper-only review of a fictional SBA service policy and identify gaps in identity, authorization, transport, resilience, and observability.

- **Required hardware:** Computer or paper worksheet; no telecom equipment required.
- **Required software:** Spreadsheet or document editor; no network tools required.
- **Architecture:** Use the Section 5 flow and trust boundaries.
- **Setup requirements:** Use fictional NF names `consumer-a.invalid`, `producer-b.invalid`, and `nrf-lab.invalid`. All certificate, token, and event details must be placeholders, never usable credentials.
- **Safe instructions:** Review a fabricated policy: consumer A may discover service X; a mock rule allows all operations on producer B; a certificate inventory has no renewal owner; logs contain a full synthetic token string. Identify least-privilege corrections, lifecycle ownership, redaction, and monitoring requirements. Record distinct decisions for discovery, peer authentication, and operation authorization. Do not run API requests, configure real certificates, or connect to a network.
- **Expected output:** A policy matrix, lifecycle checklist, and short prioritized remediation report.
- **Analysis questions:** Why is discovery not permission? Which token and certificate attributes require validation without recording secrets? What event fields support useful audit while minimizing data? How can API limits protect availability?
- **Troubleshooting:** If any sample contains a routable endpoint, real credential, or private key, stop and replace it with a nonfunctional placeholder before proceeding.
- **Security lessons learned:** Enforce identity and operation-level permission independently, manage transport credentials throughout their lifecycle, and keep audit data minimal and protected.

## 13. Example Scenarios

A fictional producer begins rejecting requests after a test trust-anchor rotation. The change review finds one mock consumer still references the previous lab trust set. The team updates the synthetic inventory, validates the change in a local model, and adds expiry/rotation ownership and alerting. No production trust material is used.

## 14. Important Terminology

SBA, SBI, NRF, NF producer, NF consumer, HTTP/2, TLS, trust anchor, certificate lifecycle, access token, scope, audience, authentication, authorization, schema validation, service mesh, and data minimization.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*: https://www.3gpp.org/dynareport/29500.htm
- 3GPP TS 29.510, *5G System; Network Function Repository Services; Stage 3*: https://www.3gpp.org/dynareport/29510.htm
- IETF RFC 9113, *HTTP/2*: https://www.rfc-editor.org/rfc/rfc9113
- IETF RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*: https://www.rfc-editor.org/rfc/rfc8446

## 16. Interview Questions

1. How do discovery, peer authentication, and API authorization differ?
2. What certificate and token lifecycle controls help prevent service outages and misuse?
3. How can proxies or service meshes create additional trust boundaries?
4. Which audit fields support detection without retaining sensitive token or subscriber data?

## 17. Knowledge Check

1. Does NRF discovery authorize every operation on a returned producer? **Answer:** No; authorization must be enforced separately and scoped to the operation.
2. Should access tokens or private keys be copied into logs for troubleshooting? **Answer:** No; logs should avoid secrets and use safe references or redacted values.
3. Does TLS alone guarantee correct application authorization? **Answer:** No; transport protection and application-level permission are distinct controls.

## 18. Summary

5G SBA security depends on explicit network-function identity, protected transport, operation-level authorization, secure credential lifecycle, constrained API behavior, and privacy-aware monitoring. Discovery, authentication, and authorization are separate decisions. The exercise is offline and synthetic, reinforcing defensive review without production credentials or network access.
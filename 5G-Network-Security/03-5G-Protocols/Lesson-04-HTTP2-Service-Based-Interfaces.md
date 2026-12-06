# Lesson 04: HTTP/2 Service-Based Interfaces

## 1. Learning Objectives

Learners will describe the role of HTTP/2 in 5G Core Service-Based Interfaces (SBIs), distinguish service discovery from API invocation and authorization, identify security controls for API communication, and conduct safe analysis using private mock services or offline data.

## 2. Introduction

The 5G Core Service-Based Architecture (SBA) lets Network Functions (NFs) expose and consume defined services. HTTP/2 is a key protocol used for SBI communication, alongside 3GPP-defined API schemas and security procedures. HTTP/2 is a transport/application protocol choice; it does not mean that every SBI endpoint is a general web service or that an endpoint is safe to expose publicly.

## 3. Technical Explanation

An NF service consumer invokes operations offered by a producer. The Network Repository Function (NRF) supports registration and discovery. HTTP/2 provides multiplexed streams over a connection and header compression; 5GC APIs use specified methods, resource paths, payload schemas, and service semantics defined in 3GPP TS 29-series documents. Implementations commonly use TLS-based protection and NF authentication/authorization in accordance with 3GPP security requirements and operator profiles.

Three controls must be kept distinct: discovery identifies potential service producers; authentication establishes peer identity; authorization determines whether that consumer may invoke a specific operation. A valid HTTP/2 connection or a successful discovery response is not proof of permission to access every API. Procedures and security profiles vary by release and deployment.

## 4. Internal Working

At a high level, an NF registers service information with the NRF. A consumer discovers a suitable producer, establishes a protected service connection, validates the peer identity, and invokes an authorized API operation using the specified schema. The producer validates request context and returns a response. Logging and telemetry record appropriate service outcomes while minimizing sensitive data. This conceptual flow omits implementation-specific proxying, certificate lifecycle, and error handling details.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as NF Consumer
  participant N as NRF
  participant P as NF Producer API
  participant TLS as Protected transport / identity checks
  C->>N: Discover required NF service
  N-->>C: Producer profile and service endpoint metadata
  C->>TLS: Establish protected HTTP/2 connection
  TLS-->>C: Peer validation and security context
  C->>P: Authorized API request (HTTP/2)
  P->>P: Authenticate, authorize, validate schema
  P-->>C: API response and status
  Note over C,P: Discovery, authentication, and authorization are separate
```

## 6. Protocols Involved

HTTP/2 is specified by IETF RFC 9113. 5GC SBA architecture is described in 3GPP TS 23.501 and service procedures in TS 23.502. TS 29.500 defines 5GS SBA technical realization; TS 29.510 defines NRF services. Security architecture and procedures are specified in TS 33.501. API details are distributed across 3GPP TS 29-series specifications. HTTP/2 must not be confused with N3 GTP-U or N4 PFCP.

## 7. Hardware Involved

SBI endpoints run on 5GC compute infrastructure such as secured servers, virtual machines, or containers. Load balancers, service proxies, network interfaces, and hardware security components may support transport and key management. Their presence does not replace correct NF authorization, secure configuration, or certificate lifecycle management.

## 8. Software and Tools

Wireshark can inspect authorized HTTP/2 captures when payload visibility and protocol context are available. `curl` or API clients may be used against a localhost-only mock service, not production 5GC endpoints. Open5GS and free5GC documentation can explain implementation-specific SBI support. Use disposable mock credentials and synthetic schemas; never point test tooling at public operator systems or use production secrets.

## 9. Real-World Applications

SBI APIs allow 5GC functions to request services such as authentication-related processing, policy interaction, and NF discovery. API-based communication enables modular evolution and scaling. It also makes API governance, schema management, rate control, and certificate operations core telecom security responsibilities.

## 10. Security Risks

Risks include weak peer authentication, overly broad API authorization, exposed endpoints, insecure TLS configuration, certificate expiration or misuse, API schema confusion, request smuggling or parser inconsistencies, excessive error disclosure, and denial-of-service. Compromised NFs may abuse valid credentials for lateral movement. Logs and API payloads may contain sensitive subscription or session context.

## 11. Detection and Defense

Restrict endpoint reachability; validate NF identities and trust chains; apply operation- and resource-level authorization; rotate and protect credentials; enforce schema validation, request-size limits, timeouts, and rate controls; and use secure API versioning. Monitor unexpected consumers, discovery anomalies, authorization failures, certificate errors, unusual response codes, request spikes, and sensitive configuration changes. Redact sensitive fields and protect logs against tampering.

## 12. Practical Lab

**Objective:** Demonstrate HTTP/2 API request/response behavior and separate authentication from authorization using a local mock service.

- **Required hardware:** Computer only.
- **Required software:** Optional local mock HTTP/2 server/client and Wireshark; alternatively a paper exercise with synthetic events.
- **Architecture:** Use the sequence diagram in Section 5.
- **Setup requirements:** Bind mock services only to localhost or a private host-only network; use disposable fabricated credentials and non-sensitive data; do not access real 5GC endpoints.
- **Safe instructions:** Define a fictional API with one allowed operation. Record three synthetic outcomes: authorized client, unknown client identity, and authenticated client without operation permission. Review only locally generated or offline captures. Do not attempt exploitation, credential guessing, or testing against external services.
- **Expected output:** A request/response matrix showing transport, peer authentication, operation authorization, and result.
- **Analysis questions:** What does HTTP/2 provide at the protocol level? Why does TLS not by itself define API authorization? What should be excluded from application logs?
- **Troubleshooting:** Confirm the client and mock server use compatible HTTP/2 settings and local certificate configuration. If only a paper exercise is available, document expected outcomes without connecting to a network.
- **Security lessons learned:** Secure SBI use requires transport protection, verified NF identity, least-privilege API authorization, and careful observability.

## 13. Example Scenarios

A synthetic NF consumer discovers a mock producer and establishes an authenticated HTTP/2 connection. It is allowed to invoke one operation; another operation returns an authorization failure. The lab records an event identifier and status without storing payload secrets or real subscriber data.

## 14. Important Terminology

SBA, SBI, HTTP/2, NF, producer, consumer, NRF, API, TLS, authentication, authorization, schema, endpoint, and certificate lifecycle. See the project glossary, IETF RFC 9113, and 3GPP TS 29-series specifications.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*: https://www.3gpp.org/dynareport/29500.htm
- 3GPP TS 29.510, *5G System; Network Function Repository Services; Stage 3*: https://www.3gpp.org/dynareport/29510.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- IETF RFC 9113, *HTTP/2*: https://www.rfc-editor.org/rfc/rfc9113

## 16. Interview Questions

1. What does HTTP/2 contribute to SBI communication, and what does it not provide by itself?
2. Distinguish NF discovery, authentication, and authorization.
3. Why should API authorization be scoped to an operation and resource?
4. What indicators could reveal misuse of an SBI endpoint?

## 17. Knowledge Check

1. Does discovering an NF service authorize every API operation? **Answer:** No.
2. Does use of HTTP/2 prove the endpoint is protected? **Answer:** No; security configuration and peer authorization must be verified.
3. Is SBI HTTP/2 the same as GTP-U on N3? **Answer:** No; they serve different control/service and user-plane roles.

## 18. Summary

HTTP/2 supports 5GC service-based API communication, while 3GPP defines the services, procedures, and security context. Discovery, peer authentication, and operation authorization are separate decisions. Safe research uses local mock services and synthetic/offline data, with restricted reachability and no production credentials.
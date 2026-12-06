# Lesson 04: 5G Service-Based Architecture

## 1. Learning Objectives

Learners will explain the 5GC Service-Based Architecture (SBA), distinguish service-based interfaces from reference points, describe Network Function (NF) service discovery and producer/consumer roles, and identify security controls for service communication and exposure.

## 2. Introduction

The 5G Core uses an SBA for interactions among many control-plane network functions. Instead of modeling every interaction only as a fixed point-to-point reference point, an NF can expose one or more services that authorized consumer NFs invoke. This architectural flexibility supports modularity and evolution, but it does not mean that services should be publicly reachable or implicitly trusted.

## 3. Technical Explanation

An NF service producer offers a defined capability; an NF service consumer invokes it. The Network Repository Function (NRF) supports NF registration and discovery according to procedures. A consumer discovers suitable producers and communicates over the relevant service-based interface (SBI). Exact service names, operations, data models, and discovery requirements are specified in 3GPP TS 29-series documents.

The SBA is distinct from user-plane forwarding. It applies principally to control-plane NF interactions; UPF user traffic follows user-plane interfaces such as N3, while SMF-UPF control uses N4/PFCP. SBA deployments use HTTP/2-based service communication and standardized security mechanisms, including NF authentication and authorization requirements. Details depend on the 3GPP release, deployment profile, and operator configuration.

## 4. Internal Working

At a high level, an NF registers its profile with the NRF. A consumer requests discovery using service and selection criteria; the NRF returns a suitable producer profile. The consumer then invokes a service operation using the applicable SBI and security context. Authorization and transport protections must validate the peer and permitted service operations. Registration and discovery do not themselves authorize every possible operation; access policy must still be enforced. 3GPP procedures define additional details and exceptions.

## 5. Architecture Diagram

```mermaid
sequenceDiagram
  participant C as NF Consumer (e.g., AMF)
  participant NRF as NRF
  participant P as NF Producer (e.g., UDM service)
  participant SEC as Security controls / trust domain
  P->>NRF: Register NF profile and service availability
  C->>NRF: Discover producer for required service
  NRF-->>C: Candidate NF profile(s)
  C->>SEC: Establish/validate authorized service communication
  SEC-->>C: Peer and authorization context
  C->>P: Invoke permitted SBI operation
  P-->>C: Service response
  Note over C,P: Discovery is not equivalent to authorization
```

## 6. Protocols Involved

SBI uses the service communication mechanisms defined by 3GPP, including HTTP/2-based APIs and relevant data encodings. NRF registration and discovery procedures are specified in TS 23.502 and associated TS 29-series API specifications. 3GPP TS 33.501 specifies security architecture and procedures. PFCP/N4 and GTP-U/N3 are separate control/user-plane mechanisms and should not be confused with SBI calls.

## 7. Hardware Involved

SBA network functions may run on operator compute, virtual machines, containers, or cloud-native infrastructure. Network interfaces, load balancers, service meshes, hardware security modules, and secure timing or logging infrastructure may support the deployment. Hardware does not replace correct API authorization, certificate/key management, network segmentation, or secure orchestration.

## 8. Software and Tools

5GC implementations provide varying levels of SBI functionality. Use official Open5GS or free5GC documentation for lab behavior and version-specific limits. Wireshark can examine authorized synthetic SBI captures; API test tools can exercise mock services on an isolated local network. Never point test clients at operator endpoints or use production credentials. Configuration secrets and captures should remain local and synthetic.

## 9. Real-World Applications

SBA enables modular NF interactions, service discovery, and functional evolution. It can support scaling and deployment changes when correctly orchestrated. Operator networks may use additional proxies or service communication arrangements, but these are implementation choices; the normative architecture and security requirements remain defined by 3GPP.

## 10. Security Risks

Threats include weak NF identity validation, overbroad service authorization, exposed APIs, unsafe discovery metadata, misconfigured certificates, insecure service meshes, parser or implementation flaws, and lateral movement after NF compromise. A reachable endpoint is not necessarily authorized, and successful discovery must not be treated as permission to invoke every operation. Logging can itself expose sensitive subscription or session context.

## 11. Detection and Defense

Use strong NF identity and credential lifecycle controls; enforce least-privilege authorization per service and operation; restrict SBI network reachability; validate certificates and trust anchors; protect NRF registration/discovery; maintain API schemas and version control; and harden orchestration. Monitor unexpected NF registrations, discovery bursts, calls from unauthorized consumers, service-level denial responses, certificate failures, and unusual request rates. Redact sensitive fields in logs and protect them against tampering and unauthorized access.

## 12. Practical Lab

**Objective:** Demonstrate why service discovery and service authorization are separate security decisions.

- **Required hardware:** Computer only.
- **Required software:** Offline diagram or spreadsheet tool; optionally a local mock HTTP API and synthetic logs.
- **Architecture:** Use the sequence diagram in Section 5.
- **Setup requirements:** Host-only network or paper exercise; synthetic NF names and credentials; no connection to a real 5GC.
- **Safe instructions:** Create two mock NF profiles and a synthetic discovery result. Define an allowlist permitting one consumer to call one mock operation. Record expected outcomes for permitted, unknown, and unauthorized requests. Do not use real 5GC endpoint addresses, credentials, or subscriber data; do not run active tests against public services.
- **Expected output:** A policy matrix and synthetic audit events distinguishing discovery from invocation authorization.
- **Analysis questions:** What should happen if a consumer discovers a producer but lacks permission? How could an attacker exploit overly broad authorization after compromising one NF? Which metadata should be redacted from logs?
- **Troubleshooting:** If using a mock API, bind only to localhost or a private host-only interface and use non-sensitive sample data. Keep test credentials disposable and local.
- **Security lessons learned:** SBA flexibility requires explicit peer identity, operation-level authorization, secure discovery, and auditable configuration.

## 13. Example Scenarios

A synthetic AMF asks a lab NRF for a service producer, receives a mock profile, and attempts a permitted service operation. A second mock consumer discovers the same producer but is denied because its role does not authorize the operation. This illustrates the difference between discoverability and access permission without involving a real subscriber or network.

## 14. Important Terminology

SBA, SBI, NF, NF service producer, NF service consumer, NRF, discovery, registration, authorization, authentication, HTTP/2, API, and trust domain. See the project glossary and 3GPP TS 23.501/33.501 for normative context.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*: https://www.3gpp.org/dynareport/29500.htm
- 3GPP TS 29.510, *5G System; Network Function Repository Services; Stage 3*: https://www.3gpp.org/dynareport/29510.htm

## 16. Interview Questions

1. What are the roles of an NF service producer and consumer?
2. What does the NRF contribute to service discovery?
3. Why is discovery not sufficient authorization?
4. Which security controls should protect SBI communication?

## 17. Knowledge Check

1. Does an NRF discovery response authorize all operations on the returned NF? **Answer:** No.
2. Is N3 user traffic an SBI interaction? **Answer:** No; N3 is a user-plane interface.
3. What is a core defensive principle for SBI access? **Answer:** Authenticate peers and enforce least-privilege authorization for services and operations.

## 18. Summary

The 5GC SBA organizes control-plane interactions as services offered by producers and invoked by consumers, with the NRF supporting discovery. Discovery, authentication, and authorization are distinct controls. Proper protection requires scoped trust, secure credentials, restricted reachability, resilient API handling, and auditable monitoring.
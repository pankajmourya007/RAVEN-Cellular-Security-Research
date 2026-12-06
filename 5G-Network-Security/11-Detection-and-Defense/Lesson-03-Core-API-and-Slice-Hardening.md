# Lesson 03: Core, API, and Slice Hardening

## 1. Learning Objectives

Learners will describe security boundaries in a 5G Core and service-based architecture, identify defensive controls for management and service APIs, explain slice isolation as a system-level responsibility, and produce a paper-based hardening review that prioritizes configuration assurance, least privilege, and safe change control.

## 2. Introduction

5G Core functions communicate through defined interfaces and, in the service-based architecture (SBA), network-function services. Network slicing can provide logically differentiated services and resource policies, but it does not eliminate shared infrastructure or automatically create strong isolation. Hardening therefore spans identities, APIs, hosts, orchestration, network paths, configuration, and operational processes. This lesson is defensive and conceptual. It does not provide exploitation steps, expose a service, scan a network, or authorize changes to any real or simulated system.

## 3. Technical Explanation

The 5G Core includes control-plane functions such as AMF, SMF, UDM, AUSF, PCF, and NRF, and user-plane handling such as UPF. SBA uses service-based interfaces between network functions; deployments may include service discovery, authorization, transport protection, API gateways, and platform controls. Security depends on correct identity binding, certificate/key lifecycle, mutual authentication where required, authorization by service and scope, message validation, secure transport, rate/resource controls, and auditable change management. The exact mechanisms and profiles depend on the applicable 3GPP release and deployment architecture.

Hardening begins with an inventory of functions, interfaces, owners, trust zones, dependencies, and management paths. Apply least privilege to service identities and operators; separate management and service planes; protect secrets; disable unnecessary services; maintain supported software; and use secure, reviewed configuration baselines. API controls should include authenticated callers, narrowly scoped authorization, input/schema validation, safe error handling, resource limits, logging that avoids secrets, and controlled versioning. Discovery and policy services require integrity, availability, and authorization protections because their decisions can influence inter-function behavior.

Slice security requires more than a slice label or identifier. Review isolation across access, transport, core functions, orchestration, shared databases, management, storage, and telemetry. Define tenant boundaries, resource quotas, admission and policy controls, and failure-domain assumptions. Shared components can create cross-slice dependencies or risks; logical separation does not prove physical isolation or confidentiality. Verify controls through configuration review and approved assurance activities, not ad hoc probing. Preserve rollback, monitoring, and service-owner approval for changes.

## 4. Internal Working

A hardening owner defines scope and an approved baseline, maps network functions, API relationships, management paths, and slice dependencies, and assigns owners. Reviewers compare documented configurations to the baseline, confirm identity and authorization design, examine secret handling and lifecycle, and record deviations with risk and remediation owner. Slice review follows dependencies across shared infrastructure rather than assuming labels imply isolation. Changes proceed through peer review, staged validation in an authorized environment, monitoring, and rollback planning. This lesson’s practical exercise is paper-only and does not access any configuration or endpoint.

## 5. Architecture Diagram

```mermaid
flowchart LR
  OP[Approved scope and service inventory] --> ID[Workload identity and least privilege]
  ID --> API[Authenticated, authorized SBA APIs]
  API --> NF[5G Core network functions]
  NF --> SLICE[Slice policy and resource boundaries]
  PLATFORM[Host, orchestration, secrets, patching] --> NF
  PLATFORM --> SLICE
  REVIEW[Configuration review, monitoring, rollback] --> API
  REVIEW --> SLICE
  EXT[Untrusted / unauthorized access] -. denied by layered controls .-> API
```

## 6. Protocols Involved

3GPP TS 23.501 describes 5GS architecture, and TS 23.502 describes procedures. SBA service-based interfaces and their security aspects are specified in applicable 3GPP documents, including TS 29.500 and TS 33.501; slice architecture and management also draw on additional 3GPP specifications. Real API methods, authorization profiles, certificates, and transport settings depend on release and implementation. This lesson uses architecture-level descriptions only. It does not specify requests, commands, endpoints, or steps for interacting with a live service.

## 7. Hardware Involved

No specialized hardware is required; paper or an offline computer is sufficient. No UE, SIM, RAN, 5G Core, server, radio, or network connection is needed. A conceptual topology review does not install or operate a core.

## 8. Software and Tools

Use a document editor or spreadsheet to complete the fictional review worksheet. No API client, scanner, configuration-management tool, cloud console, container platform, or network simulator is required. Do not query APIs, inspect real configuration, scan endpoints, or modify services. Any operational hardening must be separately authorized, change-controlled, and performed by responsible owners using approved documentation and tools.

## 9. Real-World Applications

Hardening helps reduce unauthorized service access, configuration drift, secret exposure, management-plane compromise, and unintended cross-slice impact. An inventory and documented baseline support audits and consistent change review. API identity and authorization controls can limit the impact of a compromised workload. Slice dependency mapping helps operators understand shared failure domains and design appropriate service assurances. Effectiveness depends on implementation, validation, monitoring, and lifecycle governance—not on architecture diagrams alone.

## 10. Security Risks

Misconfigured trust relationships, overly broad service identities, weak secret lifecycle, exposed management interfaces, outdated components, or insufficient API validation can undermine core security. Service discovery or policy integrity failures can affect dependent functions. Shared infrastructure and orchestration can create cross-slice exposure, resource contention, or common failure modes. Excessive logging may leak tokens, subscriber data, or topology. Unreviewed changes can cause outages or weaken boundaries; aggressive testing can itself disrupt services. A slice identifier or separate logical label is not proof of isolation.

## 11. Detection and Defense

Maintain a current asset, API, identity, dependency, and trust-boundary inventory. Use unique workload identities, least-privilege authorization, managed certificate and secret rotation, secure transport, supported software, and hardened management access. Validate API schemas and resource limits using approved tests in controlled environments; avoid logging credentials or sensitive payloads. Protect discovery, policy, orchestration, and configuration repositories with strong access controls and review. For slices, document shared dependencies, tenant boundaries, quotas, policy enforcement points, and failure modes; verify isolation claims through authorized design assurance and change review. Monitor configuration drift, privileged changes, service health, and authentication failures with privacy-aware telemetry. Test rollback and incident procedures under approved conditions.

## 12. Practical Lab

**Objective:** Conduct a paper-based hardening review of a fictional 5G Core/SBA and slice topology, identifying control gaps and proposing safe, owner-assigned improvements.

- **Required hardware:** Paper worksheet or offline computer; no network or telecom hardware.
- **Required software:** Text editor or spreadsheet; no API client, scanner, or simulator.
- **Architecture:** Use the conceptual function/API/platform/slice relationships in Section 5.
- **Setup requirements:** Use only fictional architecture `CORE-HARDEN-DEMO`; components `AMF-DEMO`, `SMF-DEMO`, `NRF-DEMO`, `UPF-DEMO`, and `OPS-PLANE-DEMO`; service labels `SBI-DEMO-A`; and slices `SLICE-DEMO-A` / `SLICE-DEMO-B`. Mock notes: two service identities share one broad role; secret-rotation ownership is unspecified; management and service-plane separation is undocumented; both slices use a shared orchestration service; API schema validation is listed as “unknown”; patch status is “not provided.” These are invented review prompts, not actual configurations or vulnerabilities.
- **Safe instructions:** On paper, make a table with columns `observation`, `risk/uncertainty`, `defensive control`, `responsible owner role`, and `safe validation evidence`. Identify at least four review priorities from the mock notes. Recommend least-privilege service identities, documented secret lifecycle, management-plane boundary review, API schema/resource-control assurance, and slice dependency/failure-domain documentation where appropriate. Mark unknowns as unknown rather than asserting a weakness exists. Prioritize improvements by service impact and dependency, include peer review and rollback/change approval, and specify only documentation or approved configuration evidence as validation. Do not access endpoints, inspect real configs, issue API requests, probe, scan, deploy, or modify any system.
- **Expected output:** A prioritized fictional hardening register, a simple boundary/dependency sketch, and a safe validation/ownership plan.
- **Analysis questions:** Why does a shared orchestration service matter to slice isolation? What risk follows from shared broad service identity? Which mock items are confirmed gaps versus missing evidence? What approvals and rollback planning should precede real configuration changes?
- **Troubleshooting:** If an unknown setting is treated as a confirmed vulnerability, revise it to an evidence request. If the proposed validation requires interacting with an endpoint or changing configuration, stop and replace it with a documented, authorized review step. If real credentials or topology are introduced, stop and follow the data owner’s handling process.
- **Security lessons learned:** Core and slice hardening is layered and lifecycle-based. Strong API identity, least privilege, platform protection, documented dependencies, and controlled changes matter; logical slice labels alone do not prove isolation.

## 13. Example Scenarios

A fictional architecture diagram shows two slices but places them on shared orchestration and a common service identity. A reviewer does not conclude that cross-slice access is possible from the diagram alone; instead, the team records the shared dependency, requests approved authorization and boundary documentation, and assigns an owner to review identity scope and failure-domain controls. No endpoint is queried and no configuration is changed as part of the exercise.

## 14. Important Terminology

5G Core, network function, SBA, service-based interface, NRF, workload identity, least privilege, authorization scope, API schema validation, secret lifecycle, management plane, network slice, shared dependency, failure domain, configuration baseline, and change control.

## 15. Research References

- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 23.502, *Procedures for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23502.htm
- 3GPP TS 29.500, *5G System; Technical Realization of Service Based Architecture; Stage 3*: https://www.3gpp.org/dynareport/29500.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- 3GPP TS 28.530, *Management and orchestration; concepts, use cases and requirements*: https://www.3gpp.org/dynareport/28530.htm
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- Applicable organizational configuration, API security, identity, change-management, and slice-isolation policies (consult current official requirements for the relevant jurisdiction).

## 16. Interview Questions

1. Why is a network slice identifier not sufficient evidence of isolation?
2. Which identity and authorization controls are important for service-based APIs?
3. How can shared orchestration or management systems affect slice security?
4. How would you validate a hardening claim without causing service impact or exceeding authorization?

## 17. Knowledge Check

1. Does a logical slice label prove independent security boundaries? **Answer:** No; shared functions, infrastructure, orchestration, and management may create dependencies.
2. Should service identities receive broad permissions for convenience? **Answer:** No; use unique identities and least-privilege scopes.
3. Does an undocumented configuration prove a vulnerability? **Answer:** No; it is an uncertainty requiring approved evidence and review.
4. Does this lesson authorize API probing or configuration changes? **Answer:** No; it is conceptual and paper-based.

## 18. Summary

Core, API, and slice hardening depends on layered controls across identity, authorization, transport, platform, configuration, orchestration, and operations. Slice assurance must account for shared dependencies and failure domains; logical separation alone is not proof. Documented baselines, least privilege, secret lifecycle, approved validation, and controlled change/rollback reduce risk. This lesson uses a fictional paper review and does not interact with or modify systems.
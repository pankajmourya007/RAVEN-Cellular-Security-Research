# Lesson 01: Isolation, Scope, and Safety Controls

## 1. Learning Objectives

Learners will define an authorized lab scope, identify network and data boundaries that prevent unintended connectivity, apply pre-run and stop-condition checks, distinguish simulated from radiating experiments, and produce a simple safety plan for a synthetic 5G security exercise.

## 2. Introduction

A 5G security lab is safe only when its authorization, resources, data, and network boundaries are understood and controlled. A private IP range or a virtual machine does not by itself isolate a lab: host routing, virtual switches, dual-homed systems, wireless adapters, remote services, and shared storage can create unexpected paths. The safest starting point is a paper or offline simulation using fabricated values. This lesson sets the scope and safety baseline for later lab activities; it does not authorize testing any real subscriber, provider, public network, or third-party system.

## 3. Technical Explanation

Scope defines the systems, people, data, time window, permitted methods, and responsible owner for an exercise. Written authorization should precede any activity that interacts with systems, networks, devices, or data. It should specify allowed targets and explicit exclusions, success criteria, contact and escalation paths, retention and cleanup, and a stop-work procedure. A course exercise limited to fictional worksheet values is deliberately narrower and requires no network interaction.

Isolation is a property of the complete path, not an address label. Review host interfaces, routes, DNS, virtual switches, container bridges, port forwarding, VPNs, Wi-Fi, Bluetooth, cellular modems, management agents, and cloud synchronization. Host-only or physically separate segments can reduce exposure when properly configured, but must be verified; disable forwarding and bridging where not required and apply deny-by-default controls. A guest VM can still reach external systems through a NAT or bridged adapter. Containers share the host kernel and are not, by themselves, a security boundary equivalent to a separate machine.

Data and media are also boundary crossings. Use invented credentials, identifiers, keys, and subscriber-like values; avoid production exports and real personal data. Treat snapshots, logs, screenshots, clipboard, shared folders, backups, and support bundles as possible egress or retention paths. Define how to stop, preserve permitted diagnostic information, notify the owner, and remove temporary data. Radio transmission introduces additional regulatory and interference risks; do not radiate or attach to public cellular networks for this course. Any RF work requires separate explicit authorization, suitable containment, and applicable regulatory review.

## 4. Internal Working

The instructor or lab owner approves a written exercise scope and assigns an accountable operator and reviewer. Before execution, the operator inventories hosts, interfaces, virtual networks, data sources, and software; confirms allowed connectivity and exclusions; checks that synthetic data is used; and records a preflight result. The operator validates that no unintended route, bridge, radio interface, or shared service is active. During the exercise, actions remain within the approved plan and are logged at an appropriate level. If a scope violation, unexpected route, real identifier, external connection, or interference concern occurs, stop immediately, disconnect or disable the affected lab path if safe, preserve minimal permitted evidence, notify the owner, and do not resume until the scope and controls are reviewed. At completion, remove temporary data and access according to the cleanup plan.

## 5. Architecture Diagram

```mermaid
flowchart LR
  AUTH[Written scope, owner, exclusions] --> PLAN[Preflight safety checklist]
  PLAN --> DATA[Fabricated data only]
  PLAN --> ISO[Verified host-only / contained boundary]
  DATA --> LAB[Offline or explicitly authorized lab activity]
  ISO --> LAB
  LAB --> MON[Observe scope and connectivity]
  MON -->|within scope| REVIEW[Record results and review]
  MON -->|unexpected path / data / RF| STOP[Stop work; isolate and notify owner]
  STOP --> REMED[Review and reauthorize before any restart]
  REVIEW --> CLEAN[Controlled cleanup and retention]
```

## 6. Protocols Involved

Later contained exercises may model 5GS registration, NAS, NGAP, PFCP, GTP-U, HTTP/2 service-based interfaces, or IMS/SIP behavior. In this lesson these are conceptual or simulated only. Network protocols do not provide authorization or guarantee isolation. Management protocols and host services such as DNS, DHCP, SSH, remote desktop, VPN, and hypervisor control can create unexpected access paths and must be included in the connectivity review. No protocol traffic needs to be generated for the practical exercise.

## 7. Hardware Involved

The recommended exercise needs only paper or a computer used offline. A future contained software lab may use a dedicated host or virtual environment, but hardware availability does not imply authorization. Disable or physically disconnect radios, Wi-Fi, Bluetooth, cellular modems, and external network links when they are not explicitly required. No SIM, radiating equipment, SDR, public-network connection, or real UE is needed here. Any RF experiment is out of scope unless separately authorized and conducted under appropriate containment and regulatory controls.

## 8. Software and Tools

Use a checklist or document editor for the lab plan. If an approved local virtual environment is used in a later exercise, document hypervisor/container versions, adapter modes, routes, firewall policy, shared folders, clipboard, port forwarding, and snapshot handling. Verify rather than assume isolation. Do not install unreviewed telecom images, expose management interfaces, bridge a lab to home, corporate, or public networks, or upload artifacts to external services. No scanning, active probing, packet transmission, or live-system interaction is part of this lesson.

## 9. Real-World Applications

Clear scope and isolation controls help operators, vendors, educators, and researchers test configurations without affecting production services, subscribers, or other tenants. Preflight checks and stop-work procedures make experiments repeatable and auditable. Fabricated data and offline models allow many protocol and security concepts to be learned without handling personal information or transmitting radio signals.

## 10. Security Risks

Risks include unauthorized testing, accidental public or corporate connectivity, bridge or route leakage, data exfiltration through NAT or shared folders, credential or subscriber-data exposure in logs and snapshots, malware in untrusted images, privilege escalation from containers or guests to the host, radio interference, and experiments continuing after scope changes. A successful ping to a private address or an apparently isolated VM is not proof that all paths are blocked. Unclear authorization, unclear ownership, or uncertain containment are reasons not to proceed.

## 11. Detection and Defense

Maintain a written scope, asset inventory, owner, approvals, permitted methods, exclusions, and stop conditions. Apply least privilege, patched and trusted software, deny-by-default filtering, separate management and test planes, disabled forwarding/bridging and unnecessary radios, and controlled storage. Inspect interfaces, routes, DNS, firewall policy, adapter modes, and shared services before and after each exercise. Use only synthetic data and controlled artifacts. Monitor for unexpected egress and preserve a simple activity log. Stop on any unexplained connectivity, real data, scope uncertainty, or interference; notify the owner and require review before restart. Clean up temporary artifacts under the approved retention plan.

## 12. Practical Lab

**Objective:** Create a safe, written boundary plan for a fictional offline 5G learning exercise and identify conditions that require stopping.

- **Required hardware:** Paper worksheet or an offline computer; no telecom or network hardware.
- **Required software:** Text editor or spreadsheet; no simulator, scanner, or packet tool.
- **Architecture:** Use the authorization → preflight → offline activity → review/stop → cleanup workflow in Section 5.
- **Setup requirements:** Use invented lab name `LAB-SCOPE-DEMO`, owner role `INSTRUCTOR-DEMO`, and fictional components `CORE-SIM-DEMO` and `UE-SIM-DEMO`. Do not launch virtual machines or connect any interface; analyze the scenario on paper.
- **Safe instructions:** Draft a one-page scope with objective, owner, authorized assets, exclusions, permitted data, time window, and stop-work contacts. For a hypothetical host-only simulation, list possible egress paths (NAT, bridge, host routes, Wi-Fi, VPN, shared folders, clipboard, cloud sync, management services) and note what must be verified or disabled. Mark the following events as stop conditions: an unexpected public route, a real identifier in a log, an unapproved target, unexpected radio activity, or unclear ownership. This is a planning-only exercise: do not run connectivity tests, start a simulator, scan, transmit, or touch any real system.
- **Expected output:** A concise fictional scope, preflight checklist, egress-path inventory, stop conditions, and cleanup statement.
- **Analysis questions:** Why is a private address range not proof of isolation? Which channels can bypass a VM's apparent boundary? Who can authorize resumption after a stop? How should evidence of an unexpected path be handled without expanding the test?
- **Troubleshooting:** If authorization, target ownership, adapter behavior, or containment cannot be established, classify the exercise as not approved and keep it offline; do not test the uncertain path to find out.
- **Security lessons learned:** Authorization, scope, isolation verification, synthetic data, least privilege, and a credible stop-work plan are prerequisites—not optional additions—to lab work.

## 13. Example Scenarios

A fictional training team plans to model 5G registration using simulated components. During preflight, the plan reveals that a proposed guest adapter is configured for bridged networking and a shared folder syncs to a cloud account. The team does not start the simulator. The owner revises the design to an offline, host-only setup, removes the shared-folder path, and reviews the controls before issuing updated authorization. The scenario demonstrates that identifying a risky path is a reason to pause, not an invitation to probe an external network.

## 14. Important Terminology

Scope, authorization, asset owner, exclusion, preflight, isolation, host-only network, NAT, bridged adapter, virtual switch, egress, management plane, synthetic data, stop-work condition, RF containment, least privilege, and cleanup.

## 15. Research References

- NIST SP 800-115, *Technical Guide to Information Security Testing and Assessment*: https://csrc.nist.gov/pubs/sp/800/115/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- NIST SP 800-125, *Guide to Security for Full Virtualization Technologies*: https://csrc.nist.gov/pubs/sp/800/125/final
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- Applicable organizational policies and local regulatory requirements for cybersecurity testing and radio-frequency emissions (consult current official sources).

## 16. Interview Questions

1. What must a written scope specify before a lab activity begins?
2. Why do NAT, private addressing, or a VM not automatically guarantee isolation?
3. What conditions should trigger a stop-work decision?
4. How can synthetic, offline exercises reduce risk while still teaching useful concepts?

## 17. Knowledge Check

1. Does a private IP range prove a lab cannot reach external systems? **Answer:** No; routing, NAT, bridges, and other interfaces may provide paths.
2. Is a virtual machine automatically a complete security boundary? **Answer:** No; the host, hypervisor, adapters, shared services, and configuration matter.
3. Should an uncertain target or unexpected route be tested to determine its owner? **Answer:** No; stop and seek documented authorization and clarification.
4. Does this lesson require live traffic, real subscriber data, or RF transmission? **Answer:** No; the exercise is planning-only, synthetic, and offline.

## 18. Summary

Safe 5G lab work starts with written authority, a narrow scope, verified isolation, synthetic data, and explicit stop and cleanup procedures. Network boundaries include hosts, adapters, routes, virtual switches, shared services, and data flows—not just IP ranges. When ownership, authorization, containment, or scope is unclear, do not proceed. This lesson’s exercise is offline and planning-only; it does not authorize live network or radio activity.
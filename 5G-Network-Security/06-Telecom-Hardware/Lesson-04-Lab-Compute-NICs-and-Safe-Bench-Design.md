# Lesson 04: Lab Compute, NICs, and Safe Bench Design

## 1. Learning Objectives

Learners will design an isolated compute environment for telecom research, distinguish management, control, and test network interfaces, apply least-privilege and containment principles, and produce a safe bench plan using synthetic systems and data.

## 2. Introduction

Telecom lab software can create radio emissions, control-plane traffic, or sensitive packet captures. Safe bench design therefore includes hosts, network interfaces, routing, virtualization, storage, power, physical access, and operational procedures. A “lab network” is not isolated merely because it uses private IP addresses; routes, bridges, Wi-Fi, VPNs, cloud links, and host forwarding can create unintended paths.

## 3. Technical Explanation

A research workstation or server may host virtual machines, containers, simulators, packet tools, and data stores. Network interface cards (NICs) connect these components to distinct security zones. A robust design separates out-of-band management, lab control, and data-plane/test traffic, with explicit firewalls and deny-by-default routing. Use dedicated host-only or physically isolated networks where feasible; avoid bridging test segments to corporate or public networks.

Virtual switches and container bridges can silently forward traffic across boundaries. Dual-homed systems may route between interfaces unless forwarding is disabled and filtering is correct. Wi-Fi, Bluetooth, cellular modems, VPNs, remote-management agents, and cloud backup can undermine isolation. Storage should be encrypted and access-controlled; snapshots and logs may retain credentials or subscriber data. Hardware inventory, patching, backups, and secure destruction are part of the bench lifecycle.

## 4. Internal Working

The lab owner defines trust zones, traffic flows, and prohibited destinations. Dedicated NICs or VLANs separate management from test traffic; firewall rules explicitly allow only required lab endpoints. Routing and forwarding are disabled unless an approved gateway is needed and then tightly controlled. Hosts use minimal services, secure boot/patching where available, role-based access, and local logging. Synthetic datasets are used by default. Periodic validation checks routes, DNS, interface bridges, wireless radios, VPNs, and egress controls before and after exercises.

## 5. Architecture Diagram

```mermaid
flowchart LR
  ADMIN[Authorized administrator] -->|Separate management NIC / ACL| MGMT[Management zone]
  MGMT --> HOST[Hardened lab host]
  HOST -->|Host-only virtual switch| SIM[Isolated simulator VMs]
  SIM -->|Private test NIC; deny by default| TEST[Lab test segment]
  DATA[Encrypted synthetic dataset store] --> HOST
  TEST -. default route blocked .-> PUBLIC[Corporate / public networks]
  WIFI[Wi-Fi, Bluetooth, VPN, cloud sync] -. disabled or policy controlled .-> PUBLIC
  LOG[Audited local logs] --> DATA
```

## 6. Protocols Involved

The bench may host IP networking, VLANs, virtualization overlays, PFCP, GTP-U, HTTP/2 SBI, SIP, or simulated radio/protocol stacks. These are lab workloads, not requirements to expose services outside the isolated environment. Network segmentation should be designed using current security guidance and documented threat models. Use RFC 1918 private addressing where suitable, but remember that private addressing alone does not provide isolation or authorization.

## 7. Hardware Involved

Typical bench components include a hardened workstation/server, multiple NICs or managed switch ports, optional firewall, UPS, encrypted storage, console access, and RF containment equipment if radio testing is separately authorized. Label interfaces and cables. Avoid unmanaged bridging devices and consumer Wi-Fi routers with unknown defaults. Physical access control protects removable storage and console ports.

## 8. Software and Tools

Use supported operating systems, hypervisors, container runtimes, host firewalls, and configuration-management tools. Disable unused interfaces and services; use host-only networks or dedicated virtual switches. Validate routes and firewall policy with benign local tests and review actual configuration. Do not use public cloud or remote tunnels for sensitive traces unless explicitly approved. Do not store credentials in images, shell history, source control, or shared logs.

## 9. Real-World Applications

Isolated benches support protocol development, security testing, interoperability, training, and incident-response simulations without impacting production systems. Network zoning makes experiments repeatable and limits blast radius. Clean synthetic datasets enable reproducible analysis while preserving subscriber privacy.

## 10. Security Risks

Risks include accidental egress, bridge misconfiguration, malware in sample files, compromised host tools, credential leakage through snapshots, unmanaged remote access, data exfiltration, and RF emission from connected devices. Shared lab accounts and persistent test credentials increase risk. A private address range does not prevent a host from routing outward or receiving inbound connections through another interface.

## 11. Detection and Defense

Document a topology and allowlist, enforce default-deny egress, separate management from workload interfaces, disable unused Wi-Fi/Bluetooth/modems, and prevent bridging unless reviewed. Use host firewalls, patched systems, MFA for administration, least privilege, encrypted storage, and auditable changes. Scan or safely inspect untrusted files in isolated environments. Validate isolation through periodic route, DNS, interface, and egress checks; review logs for unexpected connections; and securely erase retired storage.

## 12. Practical Lab

**Objective:** Design and audit a paper-only isolated lab network for a synthetic 5G-core simulator.

- **Required hardware:** Computer or paper worksheet; no live telecom equipment required.
- **Required software:** Diagram tool or spreadsheet; optional local VM manager used without external networking.
- **Architecture:** Use the zones in Section 5.
- **Setup requirements:** Draw separate management and test zones using fictional private ranges. The exercise must not connect to a real core, corporate network, cloud service, or public carrier.
- **Safe instructions:** List all host interfaces, their purpose, address zone, permitted peers, and whether forwarding is disabled. Identify bridges, VPNs, Wi-Fi, backup agents, and DNS paths that could bypass isolation. Define default-deny rules and a synthetic dataset location. Do not run scans against external addresses or change a production machine's network configuration.
- **Expected output:** A bench diagram, interface inventory, allowlist, and validation checklist covering routes, bridges, wireless radios, egress, storage, and access.
- **Analysis questions:** Why are RFC 1918 addresses not sufficient for isolation? How can dual-homing create a path between zones? What sensitive data can persist in VM snapshots? How should isolation be revalidated after updates?
- **Troubleshooting:** If the proposed design needs an external route, identify and document the business need, obtain approval, and place a controlled gateway in the design; otherwise keep the segment disconnected.
- **Security lessons learned:** Isolation is a property of verified topology and controls, not a label; minimize egress and protect data and management access.

## 13. Example Scenarios

A VM intended for an isolated simulator unexpectedly has a second bridged NIC and an active VPN interface. The lab owner stops the exercise, removes the bridge in the approved configuration, disables the unneeded route, reviews snapshots for secrets, and repeats the isolation checklist before using synthetic data.

## 14. Important Terminology

NIC, management plane, test segment, host-only network, virtual switch, bridge, dual-homing, egress, VLAN, default-deny, trust zone, snapshot, synthetic dataset, and isolation validation.

## 15. Research References

- NIST SP 800-41 Rev. 1, *Guidelines on Firewalls and Firewall Policy*: https://csrc.nist.gov/pubs/sp/800/41/r1/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- NIST SP 800-124 Rev. 2, *Guidelines for Managing the Security of Mobile Devices in the Enterprise*: https://csrc.nist.gov/pubs/sp/800/124/r2/final
- IETF RFC 1918, *Address Allocation for Private Internets*: https://www.rfc-editor.org/rfc/rfc1918
- Hypervisor and operating-system vendor documentation for host-only networks, firewalling, and interface isolation (consult current versions).

## 16. Interview Questions

1. Why is private IP addressing alone not sufficient for lab isolation?
2. What risks arise from dual-homed hosts and virtual bridges?
3. How should management and test traffic be separated?
4. What checks should be repeated after changing a hypervisor or network configuration?

## 17. Knowledge Check

1. Does a host-only network automatically protect against all host-level egress? **Answer:** No; validate interfaces, routes, services, and host configuration.
2. Should lab VMs contain production credentials in snapshots? **Answer:** No.
3. Is a VPN or cloud backup harmless to an isolated lab? **Answer:** No; these can create data paths and must be explicitly controlled.

## 18. Summary

Safe telecom research requires deliberate compute hardening, interface separation, default-deny routing, protected storage, and recurring isolation validation. Private addressing alone does not ensure containment. Prefer synthetic datasets, disable unnecessary radios and routes, and keep lab activities out of production and public networks.
# Lesson 05: Protocol Capture and Offline Analysis

## 1. Learning Objectives

Learners will describe a safe protocol-analysis workflow, explain capture provenance and completeness limits, distinguish packet filtering from evidence validation, perform basic offline analysis of synthetic traffic, and protect sensitive metadata and records.

## 2. Introduction

Packet capture analysis helps engineers understand protocol behavior and troubleshoot authorized systems. In telecom environments, captures may include subscriber identifiers, network addresses, signaling metadata, and application data. A technically valid packet capture is not automatically lawfully obtained, complete, representative, or sufficient to establish what happened. This lesson uses only synthetic files or explicitly authorized lab captures and emphasizes offline analysis.

## 3. Technical Explanation

A packet capture (PCAP/PCAPNG) records packets visible at a particular capture point and time. It may omit traffic due to interface selection, capture filters, buffer loss, encryption, tunneling, sampling, or asymmetric routing. A dissection tool interprets protocol structures; it does not prove that the captured traffic is legitimate or malicious. Analysts should preserve the original file, document its source and handling, work on a copy, and record tool/version and analysis steps.

Capture metadata includes timestamps, interface/link-layer type, packet lengths, and possibly captured-versus-original lengths. Clock accuracy, time zone, timestamp precision, truncation, and dropped-packet counters affect correlation. Display filters narrow what is shown but do not alter the underlying capture; capture filters, in contrast, can permanently omit packets at collection time. An analyst must document which was used.

Protocol dissection can identify visible structures such as GTP-U, PFCP, NAS, or HTTP/2 when the encapsulation and decoder context are available. Protected payloads may not be readable. Port numbers or packet labels alone are not definitive protocol proof. Correlation with authorized network logs and configuration context is often necessary.

## 4. Internal Working

An offline workflow begins by recording provenance and computing a cryptographic hash of the source file. The analyst makes a working copy, opens it in a trusted analysis environment, checks capture format, time range, packet counts, truncation, and any loss indicators, and then performs protocol-aware filtering and timeline analysis. Findings should separate direct observations from inferences and unknowns. When correlating files, normalize time carefully and account for clock drift, sampling, and different capture points.

## 5. Architecture Diagram

```mermaid
flowchart LR
  SRC[Authorized synthetic or lab capture] --> PRES[Provenance, scope, hash, and access controls]
  PRES --> COPY[Read-only original + analysis copy]
  COPY --> TOOL[Offline protocol dissection]
  TOOL --> OBS[Observed fields and timeline]
  OBS --> CORR[Correlation with authorized logs/configuration]
  CORR --> FIND[Findings: facts, inferences, limitations]
  FIND --> REPORT[Protected report and evidence handling]
  LIVE[Public network / private subscriber traffic] -. out of scope .-> STOP[Do not capture or analyze without explicit authority]
```

## 6. Protocols Involved

Depending on the authorized dataset, analysis may include Ethernet, IP, UDP, TCP, HTTP/2, GTP-U, PFCP, NAS, RRC, and SIP/IMS protocols. Availability of a dissector does not establish that the capture contains complete or trustworthy context. 3GPP protocol specifications define fields and procedures; IETF specifications define protocols such as TCP, TLS, and HTTP/2. Interpretation should cite the applicable release and capture conditions.

## 7. Hardware Involved

Offline analysis requires a computer with sufficient storage and memory, preferably with encrypted storage and controlled access. A separate analysis workstation or virtual machine can reduce risk from untrusted files. Live capture hardware is outside this lesson; do not attach SDRs or monitoring equipment to collect unauthorized mobile-network traffic.

## 8. Software and Tools

Wireshark provides graphical dissection and display filtering; `tshark` supports command-line offline analysis; `tcpdump` can read or write capture files but live collection must be explicitly authorized. Hashing utilities support integrity verification. Use current trusted software, isolate analysis of untrusted files, preserve originals, and avoid sending sensitive captures to public upload or analysis services.

## 9. Real-World Applications

Authorized operators and researchers use packet analysis for interoperability testing, lab troubleshooting, incident response, protocol conformance, and performance investigations. Lawful investigations rely on access-controlled operator records, validated processes, and applicable legal authority. Ordinary telephone numbers and public packet observations do not reveal another person's real-time location.

## 10. Security Risks

Captures can disclose identity-related fields, IP addresses, network topology, call/session metadata, and occasionally unencrypted content. Poor handling can cause privacy breaches or compromise investigative integrity. Analysis tools may parse maliciously malformed files; external upload can expose confidential data. Incorrect filters, missing packets, clock errors, and assumptions about encryption or protocol identification can produce false conclusions.

## 11. Detection and Defense

Minimize collection and retention, document authorization and scope, encrypt files at rest and in transit, restrict access, hash originals, and maintain an audit trail. Use isolated analysis environments and updated software. In reports, distinguish observed facts from hypotheses, note missing context and packet loss, and disclose time synchronization limits. Operators should correlate packet evidence with relevant signaling and operational logs under policy and legal controls.

## 12. Practical Lab

**Objective:** Analyze a synthetic offline capture while documenting integrity, protocol classification, and inference limits.

- **Required hardware:** Computer with adequate storage; no radio hardware.
- **Required software:** Wireshark or `tshark`; a hashing utility; synthetic training PCAP supplied or generated for the lab.
- **Architecture:** Follow the offline workflow in Section 5.
- **Setup requirements:** Disconnect from public-network capture sources. Use a copy of a synthetic file and a local analysis environment. Do not upload captures to third-party services.
- **Safe instructions:** (1) Record file origin, scope, format, and analysis tool version. (2) Compute and record a hash of the original. (3) Create a working copy. (4) Inspect packet count, time range, link type, and truncation/loss indicators. (5) Use display filters to examine only protocols represented in the synthetic dataset. (6) Record observed fields and distinguish them from interpretations. (7) Note what the capture cannot establish. Do not collect live traffic, decrypt real subscriber data, or identify people.
- **Expected output:** A short analysis worksheet with hash, provenance, observations, timeline, limitations, and a concise finding statement.
- **Analysis questions:** How does a display filter differ from a capture filter? What does a TEID or IP address establish—and not establish? How could clock drift affect event correlation? What information is lost when packets are truncated?
- **Troubleshooting:** If a protocol is not decoded, check file encapsulation and decoder support rather than guessing from port numbers. If timestamps disagree across sources, report the discrepancy and do not silently normalize it.
- **Security lessons learned:** Offline analysis is still sensitive evidence handling; provenance, minimization, integrity, and cautious inference are essential.

## 13. Example Scenarios

A synthetic PCAP shows a brief sequence of UDP-encapsulated GTP-U packets and a separate mock session log. An analyst notes the packets visible at the capture point, checks for truncation and time coverage, and correlates only using the fabricated lab mapping. The analyst does not claim that a tunnel identifier alone names a subscriber or proves call content.

## 14. Important Terminology

PCAP, PCAPNG, capture point, capture filter, display filter, dissection, packet loss, truncation, provenance, hash, timestamp, clock drift, correlation, observation, inference, and chain of custody. See the project glossary and tool documentation.

## 15. Research References

- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
- Wireshark Display Filter Reference: https://www.wireshark.org/docs/dfref/
- tcpdump manual page: https://www.tcpdump.org/manpages/tcpdump.1.html
- 3GPP TS 23.501, *System architecture for the 5G System (5GS)*: https://www.3gpp.org/dynareport/23501.htm
- 3GPP TS 29.244, *Interface between the Control Plane and the User Plane nodes*: https://www.3gpp.org/dynareport/29244.htm
- 3GPP TS 29.281, *GPRS Tunnelling Protocol User Plane (GTPv1-U)*: https://www.3gpp.org/dynareport/29281.htm
- IETF RFC 9113, *HTTP/2*: https://www.rfc-editor.org/rfc/rfc9113

## 16. Interview Questions

1. What is the difference between capture filters and display filters?
2. Why should an analyst hash and preserve the original capture?
3. What conditions can make a packet capture incomplete?
4. How should a report distinguish observed packet fields from inferred subscriber or service conclusions?

## 17. Knowledge Check

1. Does a display filter remove packets from the source file? **Answer:** No; it changes what is displayed.
2. Does a protocol label in a dissector prove that the capture is complete? **Answer:** No.
3. Can an ordinary person determine a caller's real-time location from a telephone number or generic packet capture? **Answer:** No.

## 18. Summary

Protocol capture analysis is bounded by the capture point, authorization, integrity, time quality, and available decoder context. A disciplined offline workflow preserves provenance, protects sensitive data, and separates observations from inferences. Use synthetic or explicitly authorized captures and report limitations clearly.
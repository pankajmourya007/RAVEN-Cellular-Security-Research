# Lesson 03: Wireshark, tcpdump, and Offline Analysis

## 1. Learning Objectives

Describe offline packet analysis with Wireshark and tcpdump. Record collection point, completeness, and interpretation limits.

## 2. Introduction

A fictional analyst receives an authorized offline capture. Wireshark can help inspect protocols. tcpdump documentation describes printing packets or saving them for later analysis. Neither tool proves a function decision by itself.

## 3. Technical Background

Wireshark is a network protocol analyzer with documentation and sample captures. tcpdump prints packet descriptions and can save packets to a file or read saved files. Offline analysis uses previously collected, authorized captures.

## 4. Architecture and Internal Working

Packets are collected at a stated point, stored as a capture file, and inspected offline. The analyst records interface, time basis, filters, completeness, protocol layers, and correlation with function logs.

## 5. Architecture Diagram

```mermaid
flowchart LR
  CAP[Authorized offline capture] --> WS[Wireshark inspection]
  CAP --> TD[tcpdump saved-file review]
  WS --> NOTE[Protocol observations]
  TD --> NOTE
  NOTE --> CORR[Correlate with function logs]
```

## 6. Protocols and Interfaces Involved

Captures may contain IP, UDP, TCP, TLS, HTTP/2, SIP, Diameter, GTP-U, or other protocols as observed. Encapsulation and encryption limit visibility.

## 7. Security Mechanisms

Authorized collection, minimization, protected storage, hashing, access control, and retention protect captures. A capture proves packets at the collection point, not endpoint intent.

## 8. Attack Surface Analysis

| Tool use | Can support | Cannot prove |
| --- | --- | --- |
| Wireshark offline inspection | Protocol structure and timing at capture point | Producer authorization |
| tcpdump saved-file review | Packet presence and summaries | Function-internal decision |
| Log correlation | Scoped timeline | Causation alone |

## 9. Threat Model

Unauthorized capture can expose metadata or content. Mitigation is authorization, synthetic or approved captures, minimization, and access control.

## 10. Documented Vulnerabilities and Research

Tool documentation describes packet analysis capabilities. It does not establish 5G product vulnerabilities. Basin et al. is formal analysis, not capture evidence.

## 11. Red Team Research Perspective

Record capture provenance, collection point, interval, clock source, filters, completeness, hash, and correlated log keys.

## 12. Detection and Defensive Controls

Operators protect capture systems, audit access, synchronize clocks, and retain only authorized minimized artifacts.

## 13. Research Exercise

**Objective.** Interpret a synthetic capture summary. Use Wireshark and tcpdump documentation concepts.

| Observation | Supported conclusion |
| --- | --- |
| Packet seen at collection point | Presence at that point |
| TLS handshake observed | Transport stage at that point |
| Producer log absent | Authorization unknown |

State the missing evidence needed for an authorization conclusion.

## 14. Example Scenarios

If a capture shows an SBI request but no producer log exists, report transport observation only. Do not claim the operation was allowed.

## 15. Important Terminology

*Packet capture* means a file recording observed packets. *Collection point* means where packets were obtained. *Offline analysis* means inspection after collection.

## 16. Research References

- Wireshark, *Documentation*. [Wireshark Documentation](https://www.wireshark.org/docs/)
- tcpdump, *tcpdump(1) man page*. [tcpdump man page](https://www.tcpdump.org/manpages/tcpdump.1.html)
- National Institute of Standards and Technology (NIST), SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*. [Publication record](https://csrc.nist.gov/pubs/sp/800/86/final)

## 17. Technical Interview Questions

1. What can offline inspection prove?
2. Why record the collection point?
3. How do captures differ from function logs?

## 18. Knowledge Check

1. Capture presence equals authorization? **No.**
2. tcpdump can read saved files? **Yes, per documentation.**
3. Hash proves packet truth? **No.**

## 19. Summary

Wireshark and tcpdump support authorized offline packet inspection. Conclusions require provenance, completeness, and function-log correlation.
# Lesson 02: SIM-Swapping and Account-Takeover Risks

## 1. Learning Objectives

Learners will explain SIM-swap and account-takeover risk at a defensive level, map the effects of number reassignment across telecom and online services, identify safeguards for customers and providers, and assess synthetic case records without performing social engineering or account access.

## 2. Introduction

SIM swapping is an unauthorized or fraudulent change that causes a mobile subscription to be provisioned to a different SIM/eSIM profile or device. Legitimate SIM replacement, number porting, and account recovery are essential services, but weak identity proofing or recovery controls can be abused. A compromised phone number may then enable account recovery at unrelated services. This lesson focuses on prevention, detection, and response; it does not provide scripts or procedures for impersonating customers or bypassing provider controls.

## 3. Technical Explanation

A SIM-swap incident may involve unauthorized account access, social engineering, compromised credentials, insider misuse, or abuse of a weak workflow. Once control of a number is changed, SMS-based verification and password-recovery flows may be at risk, depending on each service's design. This does not automatically grant access to every account, and a number change can also occur for legitimate reasons. Risks are amplified when a phone number is the sole recovery factor or when provider and online-service records are not updated consistently.

Defenses use layered identity proofing, transaction risk checks, step-up verification through an independent channel, notification to existing contact methods, cooling-off or review controls for high-risk changes, staff separation and audit, and secure account recovery. For online accounts, passkeys or hardware security keys and non-SMS recovery options reduce dependence on the telephone number. Controls must remain accessible and avoid discriminatory or unsafe recovery barriers.

## 4. Internal Working

A provider receives a subscriber request for SIM replacement, eSIM activation, or number porting and applies documented identity and risk controls. The transaction is recorded with operator, time, channel, and an appropriate outcome code. High-risk cases may require additional review and notifications to established contact channels. Downstream services should treat sudden number-control changes as a risk signal rather than conclusive proof of fraud. During response, providers and account owners coordinate to secure identity, restore service, revoke sessions, reset credentials through trusted channels, and preserve authorized records.

## 5. Architecture Diagram

```mermaid
flowchart LR
  CUSTOMER[Subscriber / account owner] -->|Authenticated request| PROVIDER[Mobile provider change workflow]
  PROVIDER -->|Risk review, approval, audit| PROFILE[SIM / eSIM profile association]
  PROFILE --> NOTICE[Notification to established channels]
  PROFILE --> SIGNAL[Change-of-control risk signal]
  SIGNAL --> ONLINE[Online service risk controls]
  ONLINE -->|Independent factor / passkey| ACCOUNT[Protected account]
  FRAUD[Unauthorized change attempt] -. detection and escalation .-> PROVIDER
  CUSTOMER -->|Report via trusted channel| RESPONSE[Provider and account recovery response]
  RESPONSE --> ACCOUNT
```

## 6. Protocols Involved

SIM/eSIM lifecycle and mobile authentication involve 3GPP USIM/eSIM and 5G security specifications, but a SIM swap is primarily an account and provisioning workflow risk rather than a single radio protocol exploit. Number portability and customer-authentication obligations are governed by jurisdiction-specific regulator and operator rules. Online recovery may involve SMS, authenticator applications, passkeys, WebAuthn, or hardware security keys. Security depends on implementation, recovery policy, and threat context.

## 7. Hardware Involved

Subscriber devices, SIM/eSIM-capable UEs, provider provisioning systems, identity-verification tools, and online account authenticators may be involved. A lab exercise requires no SIM, phone, carrier account, or service login. Hardware security keys or passkeys can serve as stronger account authenticators when supported, but recovery and backup procedures also require protection.

## 8. Software and Tools

Use synthetic case records, provider workflow diagrams, incident-response checklists, and account-security policy reviews. Do not contact a carrier pretending to be another person, attempt a number port, test account recovery on a real account, or use leaked personal data. Use official provider support channels and documented incident procedures for real concerns. Protect case records and redact account identifiers.

## 9. Real-World Applications

These safeguards protect mobile service continuity, financial and email accounts, enterprise identity, and user privacy. Providers use them to harden SIM replacement and porting processes; online services use them to reduce reliance on telephone numbers for authentication and recovery. Incident teams coordinate provider and service-provider actions to contain compromise and restore legitimate control.

## 10. Security Risks

Risks include weak identity proofing, compromised provider credentials, insider misuse, social engineering, insecure eSIM enrollment, rushed number-port workflows, SMS-only account recovery, inconsistent notifications, and delayed incident handling. Aggressive friction can block legitimate users, while weak controls expose accounts. Reusing the same phone number as username, second factor, and sole recovery channel creates concentration risk.

## 11. Detection and Defense

Providers should use risk-based identity proofing, least-privilege staff access, dual control for sensitive changes where appropriate, secure enrollment, tamper-evident audit, customer notifications, anomaly detection, and clear dispute/reversal procedures. Online services should offer passkeys or hardware security keys, independent recovery methods, session revocation, and risk signals for recent number changes, with privacy and data-sharing safeguards. Customers should set a provider account PIN or equivalent where offered, secure email and provider accounts, avoid SMS as the sole factor for high-impact accounts, and contact providers through verified channels if service unexpectedly stops.

## 12. Practical Lab

**Objective:** Review a fictional SIM-change incident timeline and produce a coordinated containment checklist without accessing any real account or provider workflow.

- **Required hardware:** Computer or paper worksheet; no phone or SIM required.
- **Required software:** Spreadsheet or document editor.
- **Architecture:** Use the change workflow and risk-signal path in Section 5.
- **Setup requirements:** Use fictional subscriber `SUB-DEMO`, provider `carrier-lab.invalid`, and account `service-lab.invalid`. All records must be synthetic.
- **Safe instructions:** Review fictional events: a SIM-profile change request, a notification sent to an established channel, loss of service reported later, and a mock online account recovery alert. Build a timeline with confidence, evidence owner, privacy sensitivity, and containment action. Recommend verified provider contact, account session revocation, independent-factor recovery, and evidence preservation through authorized channels. Do not contact a provider, initiate a SIM change, or attempt account recovery.
- **Expected output:** A timeline, control-gap analysis, and customer/provider response checklist.
- **Analysis questions:** Why is a number change a risk signal but not proof that an online account is compromised? Which independent factors reduce recovery dependency? How should providers balance fraud controls and legitimate access? Which records should be minimized or restricted?
- **Troubleshooting:** If a case includes real names, phone numbers, account IDs, or credentials, stop and replace them with unmistakable fictional placeholders.
- **Security lessons learned:** SIM-change workflows and online recovery need layered controls, independent factors, strong audit, and coordinated but privacy-limited response.

## 13. Example Scenarios

A fictional employee loses mobile service and receives an account-recovery notification. The response team uses verified provider and enterprise channels, disables suspicious sessions, restores account access with an independent authenticator, and asks the provider to review the synthetic change record. They do not use SMS recovery as the only proof and do not publish personal details in incident chat.

## 14. Important Terminology

SIM swap, eSIM, number porting, identity proofing, account takeover, recovery factor, passkey, WebAuthn, step-up verification, session revocation, risk signal, and cooling-off period.

## 15. Research References

- 3GPP TS 31.102, *Characteristics of the Universal Subscriber Identity Module (USIM) application*: https://www.3gpp.org/dynareport/31102.htm
- 3GPP TS 33.501, *Security architecture and procedures for 5G System*: https://www.3gpp.org/dynareport/33501.htm
- NIST SP 800-63B, *Digital Identity Guidelines: Authentication and Authenticator Management*: https://csrc.nist.gov/pubs/sp/800/63/b/4/final
- W3C Web Authentication (WebAuthn): https://www.w3.org/TR/webauthn-3/
- FCC consumer guidance on SIM swapping and port-out fraud: https://www.fcc.gov/consumers/guides/cell-phone-fraud
- Applicable national telecom regulator and provider guidance for the relevant jurisdiction (consult current official publications).

## 16. Interview Questions

1. How can a SIM change affect online accounts that use phone-based recovery?
2. Why should a recent number change be treated as a risk signal rather than proof of compromise?
3. Which provider controls reduce unauthorized SIM/eSIM changes?
4. How do passkeys or hardware security keys reduce reliance on SMS, and what recovery risks remain?

## 17. Knowledge Check

1. Does control of a phone number automatically grant access to every linked account? **Answer:** No; each service has independent authentication and recovery controls.
2. Is SMS ideal as the sole recovery factor for high-impact accounts? **Answer:** No; independent, stronger factors should be offered and protected.
3. Should an analyst attempt a real number port to validate this lab? **Answer:** No; the exercise is synthetic and offline.

## 18. Summary

SIM swaps and number-port changes can create downstream account risk, especially when phone numbers are the sole recovery mechanism. Providers and online services should use layered identity proofing, independent authenticators, secure recovery, notifications, audit, and coordinated response. This lesson uses fictional cases and excludes impersonation, real account testing, or provider workflow manipulation.
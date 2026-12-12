# Attack-Surface Map - IMSI-RAVEN

> **Purpose:** One-page index of the course's surface registers: which module defines each register, which adversary lane it belongs to, and where its strongest controls live. Registers are defined in their lessons; this map only indexes them.

## 1. Trust Boundaries (the map's foundation)

| ID | Boundary | Owner module |
| --- | --- | --- |
| TB-1 | UE ↔ RAN air interface (Um/Uu): broadcast premise, pre-AKA presentation | 01 (Lesson 05), 03 |
| TB-2 | RAN internal (Abis/Iub/Iur, X2/Xn, F1, fronthaul, O&M) | 01, 13, 14 |
| TB-3 | RAN ↔ serving core (A/Iu, S1-MME/N2, key delivery) | 01, 04, 06 |
| TB-4 | Core internal / home (MAP, Diameter, SBI, stores, resolution) | 01, 04, 06 |
| TB-5 | Inter-operator (roaming, interconnection) | 01, 06, 14 |

## 2. Register Index

| Register | Defined in | Lane(s) | Representative surfaces |
| --- | --- | --- | --- |
| ID-n identity surfaces | Module 02 Lesson 05 | A/B/D/E | ID-1 presentation; ID-2 lifecycle; ID-3 SUCI defects; ID-4 equipment; ID-5 custody; ID-6 conflation |
| T-n technique records | Module 08 Lessons 01–04 | A/B/C/D/E | T01–T22 across identity, rogue-BTS, signalling, infrastructure families |
| PSR/LS/SS privacy surfaces | Module 09 Lessons 01–03 | A/V/H/P/L | PSR-1…6; LS-1…7; SS-1…6 |
| DS/indicator families | Module 10 Lessons 01–02 | A/B (+C/D handoffs) | DS-1…6; CB/SE/RG/TR indicators |
| FA/RA forensic surfaces | Module 11 Lessons 01–02 | C/D/E | FA-1…8; RA-1…7 |
| SB/SM rogue-BTS/security-mode | Module 05 Lessons 01–06 | B/(C-LegitComp) | RS-1…5; IM-1…6; SM-1…6 |
| CL/OR cloud and O-RAN | Module 14 Lessons 03–04 | C/D/E/G-adjacent | CL-1…8; OR-1…7 |
| FW forward-looking | Module 14 Lesson 05 | A/F/S/I status | FW-1…5 |
| EV evaluation surfaces | Module 06 Lesson 06 | analytical | EV-1…5 |
| HW/SW tooling | Module 13 Lessons 01–02 | governance | HW-1…6; SW-1…6 |
| SIM/OT lab surfaces | Module 13 Lessons 03–04 | process | SIM-1…6; OT-1…6 |

## 3. Lane-to-Surface Summary

| Lane | Actor | Primary TB | Main registers |
| --- | --- | --- | --- |
| A | Passive radio observer | TB-1 (listen) | ID-2, LS, T02–T04, T16–T17 |
| B | False-cell operator | TB-1 (present) | ID-1, IM, T01/T07–T12, DG |
| C | Legitimate-infrastructure compromiser | TB-2/TB-3 | FA, RA, LA-2, SM-3 |
| D | Signalling/data intruder | TB-4/TB-5 | SS-4, RA-5, IS-1, T20 |
| E | Subscriber-data insider/platform | TB-4 | ID-5, AL-3/4, T06/T21 |
| F | Device-side adversary | UE platform | SM-6, HW-6, T15 |
| G | Provisioning/supply chain | Personalisation chain | T05, ID-3, OR-6 |
| class-c | Visited-network insider | TB-5 serving | PSR-4, SS-4 |

## 4. Strongest Controls by Surface (index)

- Presentation: SUCI correctness + serving request restraint + path closure (Modules 02, 08, 12).
- Lifecycle: reallocation/paging/mapping retention (Modules 02, 09).
- Custody: minimisation, retention, access audit (Modules 02, 11, 14).
- Transport/platform: realised domain profiles (Modules 05, 13, 14).
- Interconnection: filtering, agreements, SEPP (Modules 06, 14).
- Detection: corroborated multi-indicator with confounders (Module 10).
- Evidence: provenance, completeness, custody (Module 11).
- Claims: register IDs, grades, non-conclusions (Modules 08, 12).

## 5. How to Use

For any claim: find its TB boundary (§1), then its register (§2), then its lane (§3), then its control (§4). If a step is missing, the claim is ungraded until supplied (RESEARCH-METHODOLOGY.md §9).

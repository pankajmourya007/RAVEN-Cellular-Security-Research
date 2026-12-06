# Lesson 01: SDR and Research Platforms

## 1. Learning Objectives

Learners will explain software-defined radio (SDR) concepts, identify common receiver/transceiver components and constraints, distinguish RF observation from protocol interpretation, and plan a lawful, isolated research exercise that cannot transmit into public networks.

## 2. Introduction

An SDR implements some radio functions in software while using hardware for sampling, conversion, filtering, and RF input/output. SDRs are useful in authorized research, education, and test engineering, but their flexibility creates safety and regulatory responsibilities. This course limits radio exercises to receive-only observation of approved signals or conducted/shielded setups with explicit authorization. It does not teach acquiring subscriber traffic, impersonating a base station, or transmitting on cellular spectrum.

## 3. Technical Explanation

A typical SDR path contains an antenna or conducted RF input, filtering and gain stages, a low-noise amplifier and mixer or direct-sampling front end, analog-to-digital conversion, clocking, and digital signal processing on a host. Transmit-capable devices add digital-to-analog conversion and an RF output chain. Center frequency, instantaneous bandwidth, sample rate, dynamic range, noise figure, phase noise, spurious responses, and clock stability determine what can be measured. A capable host and suitable drivers are also required.

IQ samples represent in-phase and quadrature components of a band-limited signal. They can support analysis of modulation and channel behavior, but receiving a waveform does not grant authorization to decode protected communications or process personal data. Protocol interpretation requires standards knowledge and may be limited by encryption, synchronization, channel conditions, and incomplete capture. Product specifications and regional frequency permissions must be checked before use.

Research platforms range from low-cost receive-only dongles to wideband transceivers and integrated test systems. Device selection should follow the lab's authorized frequency, bandwidth, dynamic-range, and isolation requirements. Transmit capability should be disabled or physically disconnected when not needed, with software and hardware interlocks where available.

## 4. Internal Working

The operator configures a supported device and driver for an approved band and sample rate. The radio front end conditions the input, the ADC samples it against a local reference clock, and host software processes the stream. Buffering and timing affect continuity; clipping, overload, aliasing, and clock error can distort results. A transmit path follows the reverse direction and can radiate if connected to an antenna, so the safe course default is receive-only or a closed conducted path with attenuation and verified containment. Lab records should document hardware, firmware, gain, clock source, calibration state, and authorization.

## 5. Architecture Diagram

```mermaid
flowchart LR
  RF[Approved signal or shielded test source] --> ATT[Filter / attenuator / protected input]
  ATT --> FRONT[SDR RF front end and ADC]
  FRONT --> IQ[IQ sample stream]
  IQ --> HOST[Isolated host and analysis software]
  HOST --> FIND[Measurement and documented result]
  HOST -. optional transmit path disabled by default .-> DAC[DAC / RF output]
  DAC -. only conducted or authorized shielded setup .-> LOAD[Dummy load / attenuation / containment]
  ANT[Uncontrolled public-network antenna] -. prohibited for transmission .-> STOP[Do not radiate]
```

## 6. Protocols Involved

An SDR is a radio platform rather than a telecom protocol. Radio standards define waveform and channel behavior, while higher layers such as NR protocols are specified separately by 3GPP. Relevant references include 3GPP TS 38.211 (physical channels and modulation), TS 38.212 (multiplexing and channel coding), TS 38.213 (physical-layer control procedures), and TS 38.214 (physical-layer data procedures). Interpretation must follow the correct release and authorized test configuration.

## 7. Hardware Involved

Typical lab hardware includes an SDR, appropriate filtering/attenuation, stable clock or GPS-disciplined reference where legally and operationally appropriate, host computer, storage, and optional shielded enclosure or dummy load. A transmit-capable device should have its RF output terminated or connected through an approved conducted test chain when emissions are not authorized. Never rely on software settings alone to prevent radiation.

## 8. Software and Tools

Use vendor-supported drivers and established research applications such as GNU Radio in an isolated host. Review software licenses, device limitations, and configuration before use. Analyze prerecorded synthetic IQ or approved test vectors when possible. Keep firmware and tools current; isolate untrusted samples; and do not install tools intended to impersonate networks, harvest subscriber identifiers, or capture unauthorized communications.

## 9. Real-World Applications

SDRs support waveform research, receiver characterization, spectrum engineering, interoperability studies, education, and controlled conformance testing. They help engineers prototype digital signal processing before committing to custom radio hardware. In telecom security, they can support authorized lab validation of radio behavior, but subscriber privacy and spectrum rules remain mandatory.

## 10. Security Risks

Risks include accidental out-of-band transmission, harmful interference, unauthorized collection of private communications, malicious or malformed IQ-file exploitation, insecure host drivers, and leakage of sensitive recordings. Wideband receivers may collect more information than intended. Poor filtering or gain control can create misleading measurements, while inaccurate clocks can undermine conclusions. Device transmit power and frequency range are not permission to use them.

## 11. Detection and Defense

Adopt a documented frequency and emission authorization checklist; prefer synthetic samples, receive-only devices, dummy loads, and conducted or shielded setups; physically disconnect antennas and inhibit transmit paths when unused. Use attenuation, filtering, calibrated equipment, and output verification. Restrict access to recordings, minimize retention, hash approved datasets where needed, and keep analysis hosts patched and isolated. Monitor lab RF conditions using authorized methods and stop on unexpected emissions.

## 12. Practical Lab

**Objective:** Characterize an SDR research platform using a prerecorded synthetic signal or an internally generated baseband test vector, without transmitting over the air.

- **Required hardware:** Computer; optional receive-only SDR. Transmit-capable hardware is not required.
- **Required software:** Supported SDR driver and offline analysis software, or a provided synthetic IQ file.
- **Architecture:** Use the receive/analysis path in Section 5; no antenna transmission path is used.
- **Setup requirements:** Disconnect any transmit antenna. If a hardware output is used for a local loopback, connect only by coax through appropriate attenuation into a rated dummy load or approved shielded test fixture. Follow equipment limits and institutional authorization.
- **Safe instructions:** Record device model, supported frequency range, sample-rate limits, gain settings, and clock source from documentation. Inspect a supplied synthetic IQ file or local baseband vector. Observe how sample rate and gain affect a displayed spectrum. Do not tune to private communications, decode subscriber traffic, or radiate RF.
- **Expected output:** A short platform capability sheet and measurement note including limitations and safety controls.
- **Analysis questions:** What determines usable bandwidth? How can clipping or aliasing mislead analysis? Why does an SDR's transmit capability not imply permission to transmit? Which metadata should accompany a capture?
- **Troubleshooting:** If overload occurs, use documented attenuation or lower gain. If the device unexpectedly enters transmit mode or the output is unverified, disconnect power/RF and stop the exercise.
- **Security lessons learned:** RF capability must be bounded by authorization, containment, privacy, and reproducible measurement practice.

## 13. Example Scenarios

A university lab compares synthetic baseband test vectors using two SDR receiver configurations. One has a lower sample rate and narrower view; the other shows more bandwidth but also more noise. The report documents configuration and does not claim that a detected signal belongs to a subscriber or network.

## 14. Important Terminology

SDR, RF front end, IQ samples, ADC, DAC, sample rate, instantaneous bandwidth, dynamic range, noise figure, phase noise, aliasing, clipping, conducted test, dummy load, and shielded enclosure.

## 15. Research References

- 3GPP TS 38.211, *NR; Physical channels and modulation*: https://www.3gpp.org/dynareport/38211.htm
- 3GPP TS 38.212, *NR; Multiplexing and channel coding*: https://www.3gpp.org/dynareport/38212.htm
- 3GPP TS 38.213, *NR; Physical layer procedures for control*: https://www.3gpp.org/dynareport/38213.htm
- 3GPP TS 38.214, *NR; Physical layer procedures for data*: https://www.3gpp.org/dynareport/38214.htm
- GNU Radio documentation: https://wiki.gnuradio.org/
- National spectrum regulator rules for the lab jurisdiction (consult the current official regulator publication before any RF experiment).

## 16. Interview Questions

1. What are the main functional blocks in an SDR receive chain?
2. How do sample rate, bandwidth, and dynamic range constrain measurement?
3. Why is receiving a waveform not authorization to decode private communications?
4. What physical controls help prevent unintended radiation from transmit-capable SDRs?

## 17. Knowledge Check

1. Does a transmit-capable SDR grant permission to radiate? **Answer:** No; regulatory and institutional authorization is still required.
2. Can IQ capture quality be affected by gain, clock, and sampling choices? **Answer:** Yes.
3. Is a private subscriber capture appropriate for this lab? **Answer:** No; use synthetic or explicitly approved test data.

## 18. Summary

SDRs combine RF hardware with software signal processing and offer flexible research capability, but also create emission and privacy risks. Safe study prioritizes synthetic samples, receive-only operation, physical RF containment, documented configuration, and explicit authorization. Hardware capability is never a substitute for legal permission.
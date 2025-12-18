# OT Network Architecture

## Purpose
This architecture represents a simplified but realistic
Operational Technology (OT) environment used to study
cybersecurity risks and protections in industrial systems.

The design reflects common constraints found in industrial
networks: legacy protocols, limited authentication, and
availability-first requirements.

---

## Architecture Components

### PLC
- Technology: OpenPLC
- Protocol: Modbus TCP
- Role: Simulates an industrial controller managing process variables

### Attacker Workstation
- OS: Kali Linux
- Role: Simulates a compromised engineering workstation or insider threat

### Defender / Monitoring System
- OS: Linux
- Tools: Network IntrIDS (Suricata)
- Role: Passive monitoring and alerting of OT traffic

---

## Network Design

- Dedicated OT network segment
- Flat network topology (common in legacy OT environments)
- No authentication or encryption at protocol level

![OT Architecture](ot_network_diagram.png)

---

## Security Assumptions

- OT protocols are trusted by default
- PLC does not authenticate clients
- Availability and safety have priority over security

---

## Why This Architecture
This architecture enables:
- Clear visualization of attack paths
- Realistic placement of monitoring controls
- Demonstration of OT-specific security challenges

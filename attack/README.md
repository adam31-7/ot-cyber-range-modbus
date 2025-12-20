# Attack Scenario – Unauthorized Modbus Write

## Objective
Demonstrate how an attacker can manipulate an industrial
process by abusing the lack of authentication in Modbus TCP.

---

## Scenario Description
An attacker connects directly to a PLC over the OT network
and performs an unauthorized write operation on a Modbus register.

This simulates:
- Compromised engineering workstation
- Insider threat
- Flat OT network exposure

---

## Attack Vector
- Protocol: Modbus TCP
- Port: 502
- Function: Write Single Register

---

## Tools Used
- Python
- pymodbus
- Wireshark (traffic inspection)


## Execution
The attack script sends a Modbus write request to the PLC
without authentication or authorization checks.

Script:

---

## Impact
- Loss of integrity of industrial process data
- Potential safety and availability risks
- No native alerting at PLC level

---

## Key Takeaway
In OT environments, **simple attacks can have severe impact**
due to trusted protocols and flat network designs.

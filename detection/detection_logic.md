# Detection Logic – Modbus Attacks

## Threat Model

Modbus/TCP does not provide authentication or encryption.
Any host with network access can issue write commands to a PLC.

## Attack Pattern

The following Modbus function codes are considered high-risk:
- Function Code 5  : Write Single Coil
- Function Code 6  : Write Single Register
- Function Code 15 : Write Multiple Coils
- Function Code 16 : Write Multiple Registers

## Detection Strategy

The IDS monitors:
- Modbus write operations
- Traffic originating from non-authorized OT assets
- Abnormal frequency of write requests

This approach allows early detection of malicious activity
without impacting OT availability.

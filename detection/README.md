# OT Intrusion Detection – Modbus TCP

This module focuses on detecting malicious Modbus/TCP activity
originating from unauthorized hosts in an OT environment.

The detection strategy is based on:
- Monitoring Modbus function codes
- Identifying write operations targeting PLC registers
- Detecting protocol misuse in unauthenticated OT networks

Detection is implemented using Suricata IDS.

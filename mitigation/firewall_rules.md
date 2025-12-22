# Firewall Mitigation Rules (Conceptual)

## Allowed Traffic

- SCADA_IP → PLC_IP : TCP 502 (Modbus)
- Monitoring Systems → PLC Network (read-only)

## Denied Traffic

- Any IT/User workstation → PLC Network
- Any external network → PLC Network

## Example (Conceptual)

ALLOW 192.168.100.50 → 192.168.100.10 TCP 502
DENY  ANY → 192.168.100.10 TCP 502

## Rationale

In OT environments, firewall rules are typically enforced
by industrial firewalls or network appliances rather than
host-based mechanisms.

Rules are intentionally described at a conceptual level to:
- Remain vendor-agnostic
- Support audit and validation processes
- Avoid unintended impact on production systems

This approach aligns with OT security best practices
and IEC 62443 requirements.

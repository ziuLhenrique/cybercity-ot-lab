
#!/usr/bin/env python3

from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("127.0.0.1", port=5020)
client.connect()

coils = client.read_coils(address=0, count=6)

regs = client.read_holding_registers(address=0, count=9)
print("6 Coils:", coils.bits[:6])
print("9 holding Registers:", regs.registers)
client.close()

# Fase 1 — Reconhecimento e Leitura Modbus TCP (CyberCity / Hydraguard)

Passo a passo prático de reconhecimento e leitura passiva via Modbus TCP no laboratório local CyberCity, com cruzamento posterior dos dados na Control Room (IHM).

> Escopo: Estudo em ambiente local simulado (127.0.0.1 / Docker) para aprendizado de automação e segurança OT.

## 1. Scanner de rede direcionado com Nmap

Primeiro passo para verificar se o serviço Modbus estava respondendo nas portas de teste e salvar a saída:

nmap -p 502,5020 --script modbus-discover 127.0.0.1 -oN scan.txt

Porta identificada: 5020 OPEN.

## 2. Ambiente virtual e instalação do pymodbus

Criação do ambiente virtual Python, ativação e instalação da biblioteca pymodbus:

python3 -m venv venv
source venv/bin/activate
pip install pymodbus

## 3. Código de leitura em Python (discoverservice.py)

Script apenas em modo leitura, sem autenticação e sem envio de comandos de escrita, consultando 6 coils e 9 holding registers:

#!/usr/bin/env python3

from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("127.0.0.1", port=5020)
client.connect()

coils = client.read_coils(address=0, count=6)
regs = client.read_holding_registers(address=0, count=9)

print("6 Coils:", coils.bits[:6])
print("9 Holding Registers:", regs.registers)

client.close()

## 4. Resultado da consulta

Execução do script no ambiente de laboratório:

python3 discoverservice.py
6 Coils: [False, True, True, True, False, False]
9 holding Registers: [4708, 12457, 11662, 4000, 250, 742, 283, 5902, 5568]

Esses valores foram comparados com os indicadores da Control Room (nível, vazão, pressão, pH, cloro, comporta e bombas) para relacionar registradores e bobinas ao estado do processo.

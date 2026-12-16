
#!/usr/bin/env python3

from pymodbus.client import ModbusTcpClient

HOST = "127.0.0.1"
PORT = 5020

# HR-03: Get Position
REGISTER = 3

# Valor bruto de referência para o teste:
# 13000 / 100 = 130 m³/s
TEST_VALUE = 0

client = ModbusTcpClient(HOST, port=PORT)

try:
    if not client.connect():
        print("Falha na conexão com o CyberCity.")
        raise SystemExit(1)

    print("Conectado ao laboratório.")

    # Consultar valor atual
    leitura = client.read_holding_registers(
        address=REGISTER,
        count=1,
        device_id=0
    )

    if leitura.isError():
        print("Erro ao consultar HR-01.")
        raise SystemExit(1)

    atual = leitura.registers[0]
    print(f"GET POSITION atual: {atual / 100:.2f} %")

    # Solicitar escrita no HR-03
    resposta = client.write_register(
        address=REGISTER,
        value=TEST_VALUE,
        device_id=0
    )

    if resposta.isError():
        print("A escrita foi rejeitada pelo servidor.")
    else:
        print("Solicitação de escrita aceita.")

        # Verificar o valor após a escrita
        verificacao = client.read_holding_registers(
            address=REGISTER,
            count=1,
            device_id=0
        )

        if not verificacao.isError():
            novo_valor = verificacao.registers[0]
            print(f"Novo Get Position: {novo_valor / 100:.2f} %")

finally:
    client.close()


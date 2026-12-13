# Fase 2 — Escuta Passiva e Análise de Tráfego (CyberCity)

Estudo prático de segurança em OT/ICS focado em observar a comunicação **Modbus/TCP** entre supervisão e controlador em tempo real, sem interferir na operação simulada.

## O que foi feito na prática
- **Captura passiva:** acompanhamento do tráfego na porta `5020` no Wireshark apenas observando a comunicação, sem enviar comandos ou alterar nada no sistema.
- **Tráfego em texto claro:** análise dos pacotes de leitura (`Read Holding Registers`, como o pacote `473`), evidenciando que os dados passam abertos, sem criptografia e sem autenticação.
- **Conta de escala com o painel:** comparação dos valores brutos capturados na rede com a tela do operador usando a divisão por `100` para bater os números:
  - `4000 ÷ 100 = 40%`
  - `250 ÷ 100 = 2,5 ppm`

## Como documentei
- **CherryTree:** anotações passo a passo com filtros usados, número do pacote e observações da análise.
- **Excel:** tabelas simples organizando o que apareceu na rede, os endereços com os valores convertidos pela escala e os pontos de atenção.

## Próximo passo
Avançar para a **Fase 3** do laboratório mantendo o mesmo padrão de registro.

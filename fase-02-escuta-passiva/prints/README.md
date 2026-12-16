# Fase 2 — Escuta Passiva e Análise de Tráfego (CyberCity)

## 1. Objetivo

Realizar uma análise passiva da comunicação **Modbus/TCP** no laboratório CyberCity, utilizando Kali Linux e Wireshark para observar os pacotes trocados entre a supervisão e o controlador.

O objetivo foi identificar o protocolo utilizado, analisar os dados transmitidos, verificar a ausência de mecanismos nativos de proteção do Modbus TCP tradicional e relacionar os valores dos registradores com as informações exibidas no painel do operador.

**Ambiente:** laboratório CyberCity simulado em máquina virtual (VM).

**Ferramentas utilizadas:**
- Kali Linux — ambiente de análise.
- Wireshark — captura e inspeção de pacotes.
- CherryTree — documentação técnica.
- Microsoft Excel — organização dos registradores e conversões.

## 2. Procedimento prático

### 2.1 Preparação do ambiente

1. Iniciei a máquina virtual com Kali Linux.
2. Abri o Wireshark para iniciar a análise do tráfego.
3. Identifiquei a interface `lo` (Loopback), utilizada pela comunicação local do laboratório.
4. Selecionei a interface e iniciei a captura dos pacotes.

> **Observação:** a interface Loopback captura comunicações locais da própria máquina (`127.0.0.1`). Portanto, esta análise corresponde ao tráfego local do ambiente virtualizado, não à captura de uma rede física externa.

### 2.2 Aplicação do filtro

Para visualizar somente o tráfego relacionado à porta utilizada pelo serviço Modbus/TCP, apliquei o seguinte filtro de exibição no Wireshark:

```wireshark
tcp.port == 5020
```

O filtro permitiu localizar e examinar os pacotes relacionados à comunicação do laboratório.

### 2.3 Identificação do pacote

Durante a análise, selecionei o pacote de referência **473**, que apresentou os seguintes dados:

| Campo | Valor identificado |
|---|---|
| Interface | `lo` (Loopback) |
| Endereço de origem | `127.0.0.1` |
| Endereço de destino | `127.0.0.1` |
| Protocolo | Modbus/TCP |
| Porta de origem | `5020` |
| Porta de destino | `42712` |
| Transação | `1345` |
| Unit ID | `1` |
| Função | `03 - Read Holding Registers` |
| Tipo de mensagem | Response |

A análise identificou uma resposta a uma operação de leitura de registradores (*Read Holding Registers*).

## 3. Análise de segurança da comunicação

### 3.1 Transmissão em texto claro

A inspeção dos pacotes mostrou os dados Modbus/TCP em formato legível (*plaintext*).

O Modbus TCP tradicional não possui criptografia nativa. Diferentemente de protocolos protegidos por TLS, seus dados não são automaticamente criptografados durante a transmissão.

### 3.2 Autenticação e integridade

O protocolo Modbus TCP tradicional também não oferece autenticação de usuários ou mecanismos criptográficos nativos de integridade das mensagens.

Isso significa que a proteção da comunicação depende de controles adicionais implementados na infraestrutura, como segmentação de rede, filtragem de tráfego e mecanismos de segurança nos equipamentos e sistemas envolvidos.

### 3.3 Impacto da observação passiva

A captura realizada não enviou comandos ao controlador nem alterou os valores do processo simulado.

Entretanto, em um cenário no qual um agente não autorizado consiga acessar o tráfego da rede, a ausência de criptografia poderá permitir a observação de informações transmitidas, incluindo valores dos registradores consultados.

## 4. Conversão dos registradores e comparação com o painel

Uma das etapas mais importantes foi relacionar os valores numéricos encontrados nos pacotes com as variáveis apresentadas na interface de supervisão.

Durante a análise, identifiquei o fator de escala utilizado pelo laboratório:

**Fator de conversão: divisão por 100.**

| Valor bruto capturado | Operação | Valor convertido | Variável no painel |
|---:|---:|---:|---|
| `4000` | `4000 ÷ 100` | `40` | Válvula — 40% |
| `250` | `250 ÷ 100` | `2,5` | Dosagem — 2,5 ppm |

Essa comparação permitiu compreender como os valores armazenados e transmitidos pelos registradores são convertidos para representar as variáveis do processo na interface do operador.

## 5. Documentação e organização das evidências

### CherryTree
- Registro do procedimento de captura.
- Interface utilizada e filtro aplicado.
- Identificação do pacote de referência.
- Anotações sobre o protocolo e os campos analisados.
- Observações sobre segurança da comunicação.

### Microsoft Excel
- Organização dos ativos e registradores identificados.
- Associação dos endereços às variáveis do processo.
- Conversão dos valores brutos utilizando o fator de escala.
- Registro dos pontos de atenção encontrados.

## 6. Resultado da Fase 2

**Condição de sucesso atingida:** captura e análise dos pacotes Modbus/TCP, identificação de uma resposta `Read Holding Registers` em texto claro e correlação dos valores dos registradores com as informações exibidas no painel de supervisão.

A atividade foi realizada exclusivamente no laboratório simulado, dentro de uma máquina virtual, sem acesso ou interferência em sistemas industriais reais.

## 7. Próxima etapa

Avançar para a **Fase 3 do laboratório CyberCity**, mantendo o processo de análise, validação e documentação técnica das evidências.

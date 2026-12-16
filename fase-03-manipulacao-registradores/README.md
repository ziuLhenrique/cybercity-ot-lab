# Fase 3 — Manipulação de Registradores via Modbus TCP (Ataque 1: Transbordo de Barragem)

Este diretório documenta a análise e a execução do **Ataque 1 (Overflow the Dam)** da **Fase 3** do laboratório **CyberCity ICS/OT** (*Register & Coil Manipulation*), focado no abuso de uma interface **Modbus TCP sem autenticação** para provocar o transbordo de uma barragem simulada (**HydraGuard**).

---

## 🎯 Objetivo do Cenário (Attack 1 — Overflow the Dam)

A partir da observação do funcionamento físico da barragem na interface de monitoramento:

* A represa opera por **balanço hídrico**: a vazão de entrada (*Inflow*) eleva o nível da água (*Water Level*), enquanto a abertura da comporta (*Gate Position*) controla a vazão de saída (*Outflow*).
* Ao reduzir ou fechar a posição da comporta por meio de uma escrita não autenticada no registrador correspondente (`Gate Position`), a vazão de saída cai em relação à entrada.
* Com mais água entrando do que saindo, o nível sobe até ultrapassar o limite crítico (**acima de `85 m`**), disparando o alarme **`HIGH LEVEL`** e levando ao transbordo / ativação do vertedouro (*spillway*).

---

## 🔢 Lógica de Escalonamento Modbus TCP (`× 100`)

Em sistemas industriais que usam registradores inteiros de 16 bits (`UINT16`, com limite máximo de **`65535`**), valores decimais costumam ser escalonados por um fator multiplicador para manter as casas decimais sem usar ponto flutuante:

* **Do valor real / tela para o registrador (escrita):** `Valor Bruto = Valor Desejado × 100`
* **Do registrador para a IHM (leitura):** `Valor na Tela = Valor Bruto / 100`

### Exemplos aplicados à comporta (`Gate Position` em `%`)

* Comporta fechada (`0%`): `0 * 100 = 0`
* Abertura reduzida (`10%`): `10 * 100 = 1000` (exibido como `10.0%`)
* Referência padrão (`40%`): `40 * 100 = 4000` (exibido como `40.0%`)
* Comporta totalmente aberta (`100%`): `100 * 100 = 10000` (exibido como `100.0%`)

---

## 🧠 Principais Aprendizados

* **Entender o processo físico antes de agir:** observar *Inflow*, *Outflow*, *Gate Position* e *Water Level* permitiu identificar qual variável controlava a saída da represa e por que o fechamento da comporta elevava o nível até o transbordo.
* **Protocolos legados sem segurança nativa:** o Modbus TCP foi projetado para simplicidade e disponibilidade; sem autenticação, segmentação de rede e controle de acesso, comandos não autorizados podem alterar estados físicos críticos.
* **Escalonamento e limites de registrador:** multiplicar por `100` e respeitar o teto de 16 bits (`65535`) evita erros de interpretação de unidade ou valores inválidos.
* **Apoio de IA com ajustes manuais:** usar IA para acelerar a estrutura do script ajudou a ganhar ritmo, mas revisar, adaptar com a experiência prática em Python e testar o comportamento na mão foi o que consolidou o entendimento do ataque.

---

## 🛡️ Boas Práticas e Defesas em OT/ICS

* **Segmentação de rede (Modelo Purdue):** isolar redes de campo e controle da rede corporativa e restringir o acesso às portas Modbus TCP apenas a hosts autorizados.
* **Monitoramento e detecção de anomalias:** acompanhar mudanças bruscas de *setpoint* (como fechamento repentino de comporta) e disparos de alarmes de nível alto/baixo.
* **Intertravamentos e limites na lógica do CLP:** aplicar validações de faixa, temporizações e proteções operacionais diretamente na lógica de controle.

---

## ⚠️ Aviso de Uso Ético

Este material foi elaborado exclusivamente para fins educacionais e de prática em ambientes simulados e autorizados (como o laboratório **CyberCity ICS/OT**). Não aplique essas técnicas em sistemas reais ou infraestruturas sem autorização expressa.

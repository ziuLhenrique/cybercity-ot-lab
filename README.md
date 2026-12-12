# CyberCity OT Lab — Estudos Práticos de Automação e Segurança Industrial

Repositório de estudos práticos em ambiente simulado local (**CyberCity**) voltado à compreensão de redes industriais, comunicação **Modbus TCP**, supervisão (**IHM / SCADA**) e segurança em **Tecnologia Operacional (OT/ICS)**.

> **Escopo e ética:** Todos os testes e análises deste repositório são executados exclusivamente em ambiente local simulado (`Docker` / `localhost`) com finalidade educacional.

---

## Estrutura do Laboratório

* `fase-01-reconhecimento/` — Descoberta de serviço Modbus TCP, leitura passiva de *Coils* e *Holding Registers* e correlação com a *Control Room*.
* *(Próximas fases serão adicionadas em novas pastas conforme o avanço nos estudos.)*

---

## Fase 1 — Reconhecimento e Mapeamento Modbus TCP

Em cenários como o caso da represa **Bowman Avenue (2013)**, em que um sistema SCADA ficou exposto por meio de um modem celular, o primeiro passo é compreender como o sistema se comunica e quais variáveis ou estados ele expõe.

### O que foi feito
1. Subida do ambiente simulado via Docker e acompanhamento da operação na **Control Room**.
2. Identificação da porta Modbus em ambiente de teste com **Nmap**.
3. Execução de script em Python (`pymodbus`) **apenas em modo leitura**, sem autenticação.
4. Leitura de **6 Coils** e **9 Holding Registers** e correlação com os indicadores da tela (nível, vazão, pressão, pH, cloro, abertura de comporta e bombas).

### Reflexão de Segurança OT
A ausência de autenticação nativa em implementações clássicas de Modbus TCP reforça a importância de visibilidade, segmentação e controle rigoroso: em processos físicos reais, comandos de escrita sem controle adequado podem alterar bombas, comportas ou dosagens e gerar impacto físico (como transbordamento, falta d'água ou estresse em equipamentos).

Veja os arquivos da etapa em [`fase-01-reconhecimento/`](./fase-01-reconhecimento/).

# Orbital Centers — Dynamic Programming
### Alocação de Workloads de IA em Infraestrutura Energética Espacial

**Global Solution 2026 — FIAP | Engenharia de Software**

---

## 👥 Integrantes

| Nome | RM |
|------|----|
| João Paulo Santana Basta | 565383 |
| Kelwin Silva Bastos | 566348 |
| Bruno Costa Scuciato | 562159 |
| Luiz Fernando Balbino | 566222 |
| Vitor Mantovani Camilo | 556537 |

---

## 📋 Definição do Problema

O crescimento acelerado de sistemas de Inteligência Artificial está gerando uma crise energética na infraestrutura computacional global. Segundo a IEA (2025), data centers consumiram 415 TWh em 2024 — número que deve dobrar até 2030.

A plataforma **Orbital Centers** propõe uma solução que conecta infraestrutura espacial (satélites com geração de energia solar orbital — SBSP) a data centers remotos em regiões sem acesso a grid elétrico convencional. O desafio computacional central é: **dado um conjunto de workloads de IA com diferentes consumos e criticidades, como alocar cada um no data center mais adequado da rede, minimizando custo energético de transmissão e maximizando aproveitamento da capacidade disponível?**

---

## 🧠 Solução Implementada

O problema é modelado como um **grafo direcionado ponderado** com três camadas de nós:

```
[Satélites Orbitais] → [Estações Receptoras (Rectenas)] → [Data Centers Remotos]
```

- **Nós:** 29 no total (5 satélites + 8 estações receptoras + 16 data centers em municípios brasileiros)
- **Arestas:** 34 enlaces energéticos com peso = custo de transmissão
- **Algoritmo principal:** Dijkstra de menor custo energético
- **Fila de prioridade:** heap binário via `heapq` para ordenação de workloads por criticidade
- **Pilha de auditoria:** `deque` em modo LIFO para histórico de alocações

### Fluxo de execução

```
1. Constrói grafo de infraestrutura (29 nós, 34 arestas)
2. Carrega workloads na fila de prioridade (críticos primeiro)
3. Para cada workload, executa Dijkstra a partir de cada satélite
4. Seleciona o data center com maior disponibilidade energética
   acessível com menor custo de transmissão
5. Atualiza disponibilidade do DC alocado
6. Registra alocação na pilha de histórico
7. Gera relatório final com métricas de eficiência
```

---

## 🏗️ Estruturas de Dados Utilizadas

| Estrutura | Implementação | Uso |
|-----------|--------------|-----|
| Grafo direcionado ponderado | Dicionário de adjacência | Modelagem da infraestrutura energética |
| Fila de prioridade (min-heap) | `heapq` | Ordenação de workloads por criticidade |
| Pilha (LIFO) | `deque` | Histórico de alocações para auditoria |
| Fila de prioridade interna | `heapq` | Dijkstra de menor custo |

---

## 📁 Estrutura do Projeto

```
orbital_centers_dp/
│
├── orbital_centers_dp.py   # Código principal
└── README.md               # Este arquivo
```

---

## ▶️ Como Executar

**Pré-requisitos:** Python 3.8+. Nenhuma dependência externa necessária.

```bash
python orbital_centers_dp.py
```

**Saída esperada:**
- Carregamento da infraestrutura (29 nós)
- Enfileiramento dos 15 workloads com criticidades
- Processamento com decisão de alocação por workload
- Rota completa: Satélite → Estação Receptora → Data Center
- Histórico em pilha (mais recente primeiro)
- Relatório final com métricas de energia e CO₂

---

## 🔧 Funções Principais

| Função | Descrição |
|--------|-----------|
| `criar_grafo()` | Constrói grafo de infraestrutura com nós e arestas |
| `criar_disponibilidade()` | Calcula disponibilidade energética por data center |
| `FilaWorkloads.enfileirar()` | Insere workload na fila de prioridade |
| `FilaWorkloads.desenfileirar()` | Remove workload de maior prioridade |
| `dijkstra()` | Menor caminho energético de um satélite até todos os DCs |
| `reconstruir_caminho()` | Reconstrói rota completa via predecessores |
| `encontrar_melhor_dc()` | Seleciona DC ótimo para cada workload |
| `alocar_workloads()` | Processa fila completa e executa alocações |
| `registrar_historico()` | Empilha alocações em estrutura LIFO |
| `gerar_relatorio()` | Exibe métricas finais da sessão |

---

## 🌍 Contexto — Orbital Centers

Este módulo faz parte da plataforma **Orbital Centers**, desenvolvida como Global Solution 2026 da FIAP. A plataforma completa inclui:

- **Java DDD** — Motor de decisão orientado a objetos com gerenciamento de energia em tempo real
- **Data Science** — Análise estatística de irradiação solar orbital e consumo de data centers
- **Database Design** — Modelagem relacional da infraestrutura e histórico de decisões
- **Network (Packet Tracer)** — Infraestrutura de rede LAN via satélite para data center remoto
- **Agile** — Documentação completa com backlog, personas e requisitos
- **Dynamic Programming** — Este repositório

---

## 📊 Dados da Rede Modelada

- **Regiões cobertas:** Amazônia, Pará, Mato Grosso, Tocantins, Rondônia, Roraima, Amapá, Acre, Mato Grosso do Sul
- **Capacidade total instalada:** ~3.005 kW
- **Workloads modelados:** Inferência, Treinamento, Batch e Idle
- **Criticidades:** Crítico, Normal, Diferível

---

*FIAP — Faculdade de Informática e Administração Paulista | Global Solution 2026*
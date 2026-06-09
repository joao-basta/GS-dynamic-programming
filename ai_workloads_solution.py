import heapq
from collections import deque

def criar_grafo():
    """
    Cria o grafo de infraestrutura energética da rede
    Orbital Centers.

    Nós: satélites (SAT), estações receptoras (REC) e
    data centers remotos (DC) em municípios brasileiros.

    Arestas: enlaces energéticos com peso = custo de
    transmissão (menor = mais eficiente).

    Retorna: dicionário de adjacência com pesos.
    """
    grafo = {}

    satelites = [
        ("SAT-01", 500.0),  
        ("SAT-02", 480.0),
        ("SAT-03", 510.0),
        ("SAT-04", 490.0),
        ("SAT-05", 520.0),
    ]

    estacoes = [
        ("REC-Manaus",      300.0),
        ("REC-Belem",       280.0),
        ("REC-CampoGrande", 310.0),
        ("REC-Cuiaba",      295.0),
        ("REC-Palmas",      305.0),
        ("REC-BoaVista",    270.0),
        ("REC-Macapa",      260.0),
        ("REC-PortoVelho",  285.0),
    ]

    data_centers = [
        ("DC-Amazonas-01",      200.0, 150.0), 
        ("DC-Amazonas-02",      180.0, 90.0),
        ("DC-MatoGrosso-01",    220.0, 170.0),
        ("DC-MatoGrosso-02",    210.0, 80.0),
        ("DC-Para-01",          190.0, 140.0),
        ("DC-Para-02",          200.0, 60.0),
        ("DC-Roraima-01",       170.0, 120.0),
        ("DC-Tocantins-01",     185.0, 100.0),
        ("DC-Tocantins-02",     195.0, 150.0),
        ("DC-Rondonia-01",      175.0, 90.0),
        ("DC-Rondonia-02",      180.0, 130.0),
        ("DC-Amapa-01",         160.0, 70.0),
        ("DC-Amapa-02",         165.0, 110.0),
        ("DC-MatoGrossoSul-01", 200.0, 80.0),
        ("DC-MatoGrossoSul-02", 190.0, 160.0),
        ("DC-Acre-01",          155.0, 60.0),
    ]

    for nome, _ in satelites:
        grafo[nome] = []
    for nome, _ in estacoes:
        grafo[nome] = []
    for nome, _, _ in data_centers:
        grafo[nome] = []

    arestas_sat_rec = [
        ("SAT-01", "REC-Manaus",      1.2),
        ("SAT-01", "REC-Belem",       1.5),
        ("SAT-01", "REC-BoaVista",    1.8),
        ("SAT-02", "REC-CampoGrande", 1.3),
        ("SAT-02", "REC-Cuiaba",      1.4),
        ("SAT-02", "REC-Palmas",      1.6),
        ("SAT-03", "REC-Manaus",      1.1),
        ("SAT-03", "REC-PortoVelho",  1.3),
        ("SAT-03", "REC-Macapa",      1.7),
        ("SAT-04", "REC-Belem",       1.2),
        ("SAT-04", "REC-Palmas",      1.5),
        ("SAT-04", "REC-CampoGrande", 1.6),
        ("SAT-05", "REC-Cuiaba",      1.1),
        ("SAT-05", "REC-BoaVista",    1.4),
        ("SAT-05", "REC-Macapa",      1.9),
    ]

    arestas_rec_dc = [
        ("REC-Manaus",      "DC-Amazonas-01",      0.8),
        ("REC-Manaus",      "DC-Amazonas-02",      1.0),
        ("REC-Manaus",      "DC-Rondonia-01",      1.2),
        ("REC-Belem",       "DC-Para-01",          0.7),
        ("REC-Belem",       "DC-Para-02",          0.9),
        ("REC-Belem",       "DC-Amapa-01",         1.1),
        ("REC-CampoGrande", "DC-MatoGrossoSul-01", 0.6),
        ("REC-CampoGrande", "DC-MatoGrossoSul-02", 0.8),
        ("REC-Cuiaba",      "DC-MatoGrosso-01",    0.7),
        ("REC-Cuiaba",      "DC-MatoGrosso-02",    0.9),
        ("REC-Palmas",      "DC-Tocantins-01",     0.6),
        ("REC-Palmas",      "DC-Tocantins-02",     0.8),
        ("REC-BoaVista",    "DC-Roraima-01",       0.7),
        ("REC-BoaVista",    "DC-Amazonas-01",      1.3),
        ("REC-Macapa",      "DC-Amapa-01",         0.6),
        ("REC-Macapa",      "DC-Amapa-02",         0.8),
        ("REC-PortoVelho",  "DC-Rondonia-01",      0.7),
        ("REC-PortoVelho",  "DC-Rondonia-02",      0.9),
        ("REC-PortoVelho",  "DC-Acre-01",          1.0),
    ]

    for origem, destino, peso in arestas_sat_rec + arestas_rec_dc:
        grafo[origem].append((destino, peso))

    return grafo, satelites, estacoes, data_centers


def criar_disponibilidade(data_centers):
    """
    Calcula disponibilidade energética de cada data center.
    disponibilidade = capacidade - consumo_atual
    """
    disponibilidade = {}
    for nome, capacidade, consumo in data_centers:
        disponibilidade[nome] = round(capacidade - consumo, 2)
    return disponibilidade


class FilaWorkloads:
    """
    Fila de prioridade para workloads de IA.
    Workloads críticos têm prioridade mais alta (menor valor).
    Implementada com heap binário via heapq.
    """

    PRIORIDADE = {
        "CRITICO":   1,
        "NORMAL":    2,
        "DIFERIVEL": 3
    }

    def __init__(self):
        self._heap = []
        self._contador = 0  

    def enfileirar(self, nome, tipo, criticidade, consumo_watts, deadline):
        prioridade = self.PRIORIDADE.get(criticidade, 3)
        heapq.heappush(
            self._heap,
            (prioridade, self._contador, {
                "nome":          nome,
                "tipo":          tipo,
                "criticidade":   criticidade,
                "consumo_watts": consumo_watts,
                "deadline":      deadline
            })
        )
        self._contador += 1
        print(f"  [FILA] Workload '{nome}' enfileirado | "
              f"Criticidade: {criticidade} | Consumo: {consumo_watts}W")

    def desenfileirar(self):
        if self._heap:
            _, _, workload = heapq.heappop(self._heap)
            return workload
        return None

    def esta_vazia(self):
        return len(self._heap) == 0

    def tamanho(self):
        return len(self._heap)


def dijkstra(grafo, origem):
    """
    Algoritmo de Dijkstra adaptado para encontrar o caminho
    de menor custo energético de um nó origem (satélite) até
    todos os data centers da rede.

    Usa fila de prioridade (min-heap) internamente.

    Retorna: dicionário de custos mínimos e predecessores.
    """
    custos = {no: float('inf') for no in grafo}
    custos[origem] = 0
    predecessores = {no: None for no in grafo}
    visitados = set()

    heap = [(0, origem)]

    while heap:
        custo_atual, no_atual = heapq.heappop(heap)

        if no_atual in visitados:
            continue
        visitados.add(no_atual)

        for vizinho, peso in grafo.get(no_atual, []):
            novo_custo = custo_atual + peso
            if novo_custo < custos[vizinho]:
                custos[vizinho] = novo_custo
                predecessores[vizinho] = no_atual
                heapq.heappush(heap, (novo_custo, vizinho))

    return custos, predecessores


def reconstruir_caminho(predecessores, origem, destino):
    """
    Reconstrói o caminho completo de origem até destino
    usando o dicionário de predecessores do Dijkstra.
    """
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = predecessores[atual]
    caminho.reverse()
    if caminho[0] == origem:
        return caminho
    return []



def encontrar_melhor_dc(grafo, satelites, disponibilidade, consumo_workload):
    """
    Para cada satélite disponível, executa Dijkstra e encontra
    o data center com maior disponibilidade energética acessível
    com custo mínimo que comporte o consumo do workload.

    Retorna: melhor DC, satélite de origem, custo e caminho.
    """
    melhor_dc = None
    melhor_disponibilidade = -1
    melhor_custo = float('inf')
    melhor_caminho = []
    melhor_satelite = None

    for nome_sat, _ in satelites:
        custos, predecessores = dijkstra(grafo, nome_sat)

        for dc, disponivel in disponibilidade.items():
            if disponivel >= consumo_workload:
                custo = custos[dc]
                if custo < float('inf'):
                    if (disponivel > melhor_disponibilidade or
                            (disponivel == melhor_disponibilidade and custo < melhor_custo)):
                        melhor_disponibilidade = disponivel
                        melhor_custo = custo
                        melhor_dc = dc
                        melhor_satelite = nome_sat
                        melhor_caminho = reconstruir_caminho(predecessores, nome_sat, dc)

    return melhor_dc, melhor_satelite, melhor_custo, melhor_caminho, melhor_disponibilidade


def alocar_workloads(fila_workloads, grafo, satelites, disponibilidade):
    """
    Processa todos os workloads da fila de prioridade,
    alocando cada um no data center mais adequado da rede.

    Atualiza disponibilidade após cada alocação.
    Workloads sem DC disponível são diferidos.

    Retorna: lista de alocações e lista de diferidos.
    """
    alocacoes = []
    diferidos = []

    print("\n" + "="*60)
    print("  PROCESSANDO FILA DE WORKLOADS")
    print("="*60)

    while not fila_workloads.esta_vazia():
        workload = fila_workloads.desenfileirar()
        nome     = workload["nome"]
        consumo  = workload["consumo_watts"]

        print(f"\n[PROCESSANDO] '{nome}' | "
              f"Tipo: {workload['tipo']} | "
              f"Consumo: {consumo}W | "
              f"Criticidade: {workload['criticidade']}")

        dc, sat, custo, caminho, disponivel = encontrar_melhor_dc(
            grafo, satelites, disponibilidade, consumo
        )

        if dc:
            disponibilidade[dc] -= consumo
            alocacoes.append({
                "workload":    nome,
                "dc":          dc,
                "satelite":    sat,
                "custo":       round(custo, 3),
                "caminho":     " → ".join(caminho),
                "consumo":     consumo,
                "disponivel":  round(disponivel, 2)
            })
            print(f"  [ALOCADO] → {dc}")
            print(f"  Rota: {' → '.join(caminho)}")
            print(f"  Custo energetico: {round(custo, 3)} | "
                  f"Disponibilidade restante: {round(disponibilidade[dc], 2)} kW")
        else:
            diferidos.append(workload)
            print(f"  [DIFERIDO] Nenhum DC disponivel para '{nome}' "
                  f"(consumo: {consumo}W)")

    return alocacoes, diferidos


def registrar_historico(alocacoes):
    """
    Registra as alocações em uma pilha (LIFO) para
    auditoria e rollback. A última alocação fica no topo.
    Usa deque como pilha eficiente.
    """
    pilha = deque()
    for alocacao in alocacoes:
        pilha.append(alocacao)
    return pilha


def exibir_historico(pilha):
    """
    Exibe o histórico de alocações do mais recente
    para o mais antigo (ordem LIFO da pilha).
    """
    print("\n" + "="*60)
    print("  HISTORICO DE ALOCACOES (mais recente primeiro)")
    print("="*60)

    temp = list(pilha)
    for alocacao in reversed(temp):
        print(f"  Workload : {alocacao['workload']}")
        print(f"  DC       : {alocacao['dc']}")
        print(f"  Satelite : {alocacao['satelite']}")
        print(f"  Rota     : {alocacao['caminho']}")
        print(f"  Custo    : {alocacao['custo']}")
        print(f"  Consumo  : {alocacao['consumo']}W")
        print("-"*40)


def gerar_relatorio(alocacoes, diferidos, disponibilidade):
    """
    Gera relatório executivo com métricas de eficiência
    da sessão de alocação de workloads.
    """
    print("\n" + "="*60)
    print("  RELATORIO FINAL — ORBITAL CENTERS")
    print("="*60)

    total_consumo = sum(a["consumo"] for a in alocacoes)
    reducao_co2   = (total_consumo / 1000) * 0.233

    print(f"  Workloads alocados  : {len(alocacoes)}")
    print(f"  Workloads diferidos : {len(diferidos)}")
    print(f"  Energia alocada     : {total_consumo:.2f} W")
    print(f"  Reducao CO2 estimada: {reducao_co2:.4f} kg")

    print("\n  Disponibilidade restante por Data Center:")
    for dc, disp in sorted(disponibilidade.items(), key=lambda x: -x[1]):
        barra = "█" * int(disp / 10)
        print(f"    {dc:<30} {disp:>6.1f} kW  {barra}")

    if diferidos:
        print("\n  Workloads diferidos (sem DC disponivel):")
        for w in diferidos:
            print(f"    - {w['nome']} | {w['consumo_watts']}W | {w['criticidade']}")


def main():
    print("="*60)
    print("  ORBITAL CENTERS — Alocacao de Workloads de IA")
    print("  Dynamic Programming — Grafos e Filas de Prioridade")
    print("="*60)

    grafo, satelites, estacoes, data_centers = criar_grafo()
    disponibilidade = criar_disponibilidade(data_centers)

    print(f"\n[INFRAESTRUTURA] {len(grafo)} nos carregados:")
    print(f"  Satelites        : {len(satelites)}")
    print(f"  Estacoes rec.    : {len(estacoes)}")
    print(f"  Data Centers     : {len(data_centers)}")

    total_nos = len(satelites) + len(estacoes) + len(data_centers)
    total_arestas = sum(len(v) for v in grafo.values())
    print(f"  Total de nos     : {total_nos}")
    print(f"  Total de arestas : {total_arestas}")

    print("\n[FILA] Carregando workloads de IA...")
    fila = FilaWorkloads()

    workloads = [
        ("GPT-Inferencia-Prod",      "INFERENCIA",  "CRITICO",   45.0,  "2026-06-10"),
        ("BERT-Classificacao",       "INFERENCIA",  "CRITICO",   38.0,  "2026-06-10"),
        ("ResNet-ImageClassif",      "INFERENCIA",  "NORMAL",    52.0,  "2026-06-11"),
        ("LLaMA-Treinamento-v1",     "TREINAMENTO", "NORMAL",   180.0,  "2026-06-15"),
        ("Stable-Diffusion-Batch",   "BATCH",       "NORMAL",    95.0,  "2026-06-12"),
        ("GPT4-FineTuning",          "TREINAMENTO", "NORMAL",   160.0,  "2026-06-14"),
        ("YOLO-Deteccao-Obj",        "INFERENCIA",  "CRITICO",   41.0,  "2026-06-10"),
        ("Whisper-Transcricao",      "INFERENCIA",  "NORMAL",    33.0,  "2026-06-11"),
        ("T5-Sumarizacao",           "BATCH",       "DIFERIVEL", 72.0,  "2026-06-20"),
        ("CLIP-MultiModal",          "INFERENCIA",  "NORMAL",    48.0,  "2026-06-12"),
        ("AlphaFold-Proteinas",      "TREINAMENTO", "DIFERIVEL", 200.0, "2026-06-30"),
        ("XGBoost-Fraude",           "INFERENCIA",  "CRITICO",   28.0,  "2026-06-10"),
        ("LSTM-Previsao",            "BATCH",       "NORMAL",    65.0,  "2026-06-13"),
        ("Transformer-NLP",          "TREINAMENTO", "NORMAL",   140.0,  "2026-06-16"),
        ("CNN-Satelite-Img",         "INFERENCIA",  "CRITICO",   55.0,  "2026-06-10"),
    ]

    for nome, tipo, crit, consumo, deadline in workloads:
        fila.enfileirar(nome, tipo, crit, consumo, deadline)

    print(f"\n[FILA] {fila.tamanho()} workloads na fila.")

    alocacoes, diferidos = alocar_workloads(fila, grafo, satelites, disponibilidade)

    pilha_historico = registrar_historico(alocacoes)
    exibir_historico(pilha_historico)

    gerar_relatorio(alocacoes, diferidos, disponibilidade)


if __name__ == "__main__":
    main()
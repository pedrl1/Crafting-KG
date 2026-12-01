from collections import deque

def shortest_path(graph, start, target):
    if start == target:
        return [start]

    fila = deque([(start, [start])])
    visitados = {start}

    while fila:
        atual, caminho = fila.popleft()

        for vizinho in graph.next_to_eachother(atual):
            if vizinho == target:
                return caminho + [vizinho]
            
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append((vizinho, caminho + [vizinho]))

    return None
from collections import defaultdict, deque
import math

grafo = defaultdict(set)

with open("input.txt") as f:
    for linea in f:
        linea = linea.strip()
        if not linea:
            continue
        nodo, vecinos = linea.split("-")
        for v in vecinos.split(","):
            grafo[nodo].add(v)
            grafo[v].add(nodo)

lado = math.isqrt(len(grafo))
distancia_centro = lado - 1

esquinas = [nodo for nodo, vecinos in grafo.items() if len(vecinos) == 2]

def bfs(inicio):
    distancias = {inicio: 0}
    cola = deque([inicio])
    while cola:
        nodo = cola.popleft()
        for vecino in grafo[nodo]:
            if vecino not in distancias:
                distancias[vecino] = distancias[nodo] + 1
                cola.append(vecino)
    return distancias

distancias_esquinas = [bfs(esquina) for esquina in esquinas]

centro = [
    nodo for nodo in grafo
    if all(distancias[nodo] == distancia_centro for distancias in distancias_esquinas)
]

print("Centro:", centro)
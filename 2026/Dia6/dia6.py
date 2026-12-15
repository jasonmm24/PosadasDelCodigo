from collections import defaultdict, deque
import math

grafo = defaultdict(set)

with open("input.txt") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if not linea:
            continue
        nodo, vecinos = linea.split("-")
        for v in vecinos.split(","):
            grafo[nodo].add(v)
            grafo[v].add(nodo)

lado = math.isqrt(len(grafo))
dist_centro = lado - 1

esquinas = [nodo for nodo, vecinos in grafo.items() if len(vecinos) == 2]

def bfs(inicio):
    dist = {inicio: 0}
    cola = deque([inicio])
    while cola:
        nodo = cola.popleft()
        for vecino in grafo[nodo]:
            if vecino not in dist:
                dist[vecino] = dist[nodo] + 1
                cola.append(vecino)
    return dist

dist_esq = [bfs(esquina) for esquina in esquinas]

centro = [
    nodo for nodo in grafo
    if all(dist[nodo] == dist_centro for dist in dist_esq)
]

print(centro[0])
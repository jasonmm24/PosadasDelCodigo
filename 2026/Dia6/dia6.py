"""Dia 6, parte uno.

Convierte las conexiones del manual en un grafo no dirigido. Luego usa BFS
desde las esquinas para localizar el nodo que esta a la misma distancia de todas.
"""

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

n = math.isqrt(len(grafo))
dist_objetivo = n - 1

esquinas = [nodo for nodo, vecinos in grafo.items() if len(vecinos) == 2]

def bfs(inicio):
    dist = {inicio: 0}
    cola = deque([inicio])
    while cola:
        actual = cola.popleft()
        for vecino in grafo[actual]:
            if vecino not in dist:
                dist[vecino] = dist[actual] + 1
                cola.append(vecino)
    return dist

distancias_esquinas = [bfs(e) for e in esquinas]

centro = [
    nodo for nodo in grafo
    if all(d[nodo] == dist_objetivo for d in distancias_esquinas)
]

print("Centro:", centro)
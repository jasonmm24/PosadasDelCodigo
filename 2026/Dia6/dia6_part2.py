"""Dia 6, parte dos.

Asigna coordenadas relativas al grafo y prueba las ocho transformaciones
rotacionales/reflejas. Para cada una traslada el resultado hasta coincidir
con las coordenadas objetivo de las luces 1, 2 y 3.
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

A = esquinas[0]
dist_A = bfs(A)
B = [e for e in esquinas if dist_A[e] == n - 1][0]
dist_B = bfs(B)

pos = {}
for u in grafo:
    r = (dist_A[u] + dist_B[u] - (n - 1)) // 2
    c = (dist_A[u] - dist_B[u] + (n - 1)) // 2
    pos[u] = (r, c)

def transformaciones(r, c):
    return [
        (r, c), (c, -r), (-r, -c), (-c, r),
        (r, -c), (-c, -r), (-r, c), (c, r)
    ]

objetivos = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35),
}

for i in range(8):
    t1x, t1y = transformaciones(*pos['1'])[i]
    dx = objetivos['1'][0] - t1x
    dy = objetivos['1'][1] - t1y

    if all(
        (transformaciones(*pos[k])[i][0] + dx, transformaciones(*pos[k])[i][1] + dy) == coord
        for k, coord in objetivos.items()
    ):
        x, y = transformaciones(*pos['2026'])[i]
        print(f"Coordenadas: {x + dx},{y + dy}")
        break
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
esquinas = [nodo for nodo, vecinos in grafo.items() if len(vecinos) == 2]

def bfs(inicio):
    """Devuelve cuántos cables separan el inicio de cada luz."""
    distancias = {inicio: 0}
    cola = deque([inicio])
    while cola:
        nodo = cola.popleft()
        for vecino in grafo[nodo]:
            if vecino not in distancias:
                distancias[vecino] = distancias[nodo] + 1
                cola.append(vecino)
    return distancias

esquina_a = esquinas[0]
dist_a = bfs(esquina_a)
esquina_b = [esquina for esquina in esquinas if dist_a[esquina] == lado - 1][0]
dist_b = bfs(esquina_b)

coordenadas = {}
for nodo in grafo:
    fila = (dist_a[nodo] + dist_b[nodo] - (lado - 1)) // 2
    columna = (dist_a[nodo] - dist_b[nodo] + (lado - 1)) // 2
    coordenadas[nodo] = (fila, columna)

def transformaciones(r, c):
    """Lista los giros y reflejos posibles de una coordenada."""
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
    x1, y1 = transformaciones(*coordenadas['1'])[i]
    dx = objetivos['1'][0] - x1
    dy = objetivos['1'][1] - y1

    if all(
        (transformaciones(*coordenadas[nombre])[i][0] + dx,
         transformaciones(*coordenadas[nombre])[i][1] + dy) == objetivo
        for nombre, objetivo in objetivos.items()
    ):
        x, y = transformaciones(*coordenadas['2026'])[i]
        print(f"Coordenadas: {x + dx},{y + dy}")
        break
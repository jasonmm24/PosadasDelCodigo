import heapq
import re
from collections import deque


def dist_puertas(mapa):
    filas = len(mapa)
    columnas = len(mapa[0])
    puertas = {}
    for c in range(columnas):
        if mapa[0][c] == '.':
            puertas['N'] = (0, c)
        if mapa[filas - 1][c] == '.':
            puertas['S'] = (filas - 1, c)
    for r in range(filas):
        if mapa[r][0] == '.':
            puertas['W'] = (r, 0)
        if mapa[r][columnas - 1] == '.':
            puertas['E'] = (r, columnas - 1)

    res = {}
    for p1, inicio in puertas.items():
        dist = {inicio: 0}
        cola = deque([inicio])
        while cola:
            r, c = cola.popleft()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < filas and 0 <= nc < columnas:
                    if mapa[nr][nc] != '.' or (nr, nc) in dist:
                        continue
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    cola.append((nr, nc))
        for p2, fin in puertas.items():
            if fin in dist:
                res[(p1, p2)] = dist[fin]
    return res


def buscar_costos(plantilla, rutas, inicio):
    filas = len(plantilla)
    columnas = len(plantilla[0])
    dist = {n: 0 for n in inicio}
    pq = [(0, n) for n in inicio]
    heapq.heapify(pq)
    INF = 10**30

    while pq:
        du, u = heapq.heappop(pq)
        if du > dist[u]:
            continue
        r, c, s = u

        sub = rutas[plantilla[r][c]]
        for s2 in ('N', 'S', 'W', 'E'):
            if (s, s2) in sub:
                v = (r, c, s2)
                nd = du + sub[(s, s2)]
                if nd < dist.get(v, INF):
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        if s == 'E' and c + 1 < columnas:
            v = (r, c + 1, 'W')
        elif s == 'W' and c - 1 >= 0:
            v = (r, c - 1, 'E')
        elif s == 'S' and r + 1 < filas:
            v = (r + 1, c, 'N')
        elif s == 'N' and r - 1 >= 0:
            v = (r - 1, c, 'S')
        else:
            continue

        if du + 1 < dist.get(v, INF):
            dist[v] = du + 1
            heapq.heappush(pq, (du + 1, v))

    return dist

with open("input.txt") as archivo:
    texto = archivo.read()

habitaciones = {}
bloques = re.split(r'Room "(.)":', texto)[1:]
for i in range(0, len(bloques), 2):
    nombre = bloques[i]
    partes = [p.strip().splitlines() for p in bloques[i + 1].strip().split("\n\n") if p.strip()]
    habitaciones[nombre] = (partes[0], partes[1])

rutas = {nombre: dist_puertas(mun) for nombre, (_, mun) in habitaciones.items()}

for nivel in range(1, 10):
    nuevas = {}
    for nombre, (plantilla, _) in habitaciones.items():
        R, C = len(plantilla), len(plantilla[0])
        bordes = {
            'N': [(0, c, 'N') for c in range(C)],
            'S': [(R - 1, c, 'S') for c in range(C)],
            'W': [(r, 0, 'W') for r in range(R)],
            'E': [(r, C - 1, 'E') for r in range(R)],
        }
        res = {}
        for s1 in ('N', 'S', 'W', 'E'):
            dist = buscar_costos(plantilla, rutas, bordes[s1])
            for s2 in ('N', 'S', 'W', 'E'):
                mejor = min((dist[n] for n in bordes[s2] if n in dist), default=None)
                if mejor is not None:
                    res[(s1, s2)] = mejor
        nuevas[nombre] = res
    rutas = nuevas

print(rutas['T'][('W', 'E')])
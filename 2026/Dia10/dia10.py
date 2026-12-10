from collections import deque


def bfs_distancias(mapa, inicio):
    filas = len(mapa)
    columnas = len(mapa[0])
    dist = {inicio: 0}
    cola = deque([inicio])
    while cola:
        r, c = cola.popleft()
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < filas and 0 <= nc < columnas:
                if mapa[nr][nc] == '#' or (nr, nc) in dist:
                    continue
                dist[(nr, nc)] = dist[(r, c)] + 1
                cola.append((nr, nc))
    return dist


def costo_minimo_asignacion(costo):
    """Calcula el costo mínimo asignando un refugio distinto a cada robot."""
    n, m = len(costo), len(costo[0])
    u = [0] * (n + 1)
    v = [0] * (m + 1)
    p = [0] * (m + 1)
    way = [0] * (m + 1)
    INF = 10**18

    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [INF] * (m + 1)
        usado = [False] * (m + 1)
        while True:
            usado[j0] = True
            i0 = p[j0]
            delta = INF
            j1 = 0
            for j in range(1, m + 1):
                if not usado[j]:
                    cur = costo[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(m + 1):
                if usado[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    return -v[0]


with open("input.txt") as f:
    bloques = [b.strip().splitlines() for b in f.read().strip().split("\n\n") if b.strip()]

producto = 1
INF = 10**12

for idx, mapa in enumerate(bloques, 1):
    robots = [(r, c) for r, fila in enumerate(mapa) for c, ch in enumerate(fila) if ch == '@']
    refugios = [(r, c) for r, fila in enumerate(mapa) for c, ch in enumerate(fila) if ch == 'S']

    matriz_costos = []
    for rob in robots:
        d = bfs_distancias(mapa, rob)
        matriz_costos.append([d.get(s, INF) for s in refugios])

    min_pasos = costo_minimo_asignacion(matriz_costos)
    print(f"Región {idx}: {min_pasos} pasos")
    producto *= min_pasos

print("Producto total:", producto)
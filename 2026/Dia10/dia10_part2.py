from collections import deque
import heapq

DIRECCIONES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def resolver_region(mapa):
    filas = len(mapa)
    columnas = len(mapa[0])
    cell_id = {}
    id_rc = []
    robots = []
    refugios = set()

    for r, fila in enumerate(mapa):
        for c, ch in enumerate(fila):
            if ch != '#':
                cid = len(id_rc)
                cell_id[(r, c)] = cid
                id_rc.append((r, c))
                if ch == '@':
                    robots.append(cid)
                elif ch == 'S':
                    refugios.add(cid)

    V = len(id_rc)

    nxt = [[0] * V for _ in range(4)]
    for u, (r, c) in enumerate(id_rc):
        for d, (dr, dc) in enumerate(DIRECCIONES):
            nxt[d][u] = cell_id.get((r + dr, c + dc), u)

    dist = [10**9] * V
    cola = deque(refugios)
    for s in refugios:
        dist[s] = 0
    while cola:
        u = cola.popleft()
        du = dist[u] + 1
        for d in range(4):
            v = nxt[d][u]
            if dist[v] > du:
                dist[v] = du
                cola.append(v)

    comp = [-1] * V
    cid_comp = 0
    for u in range(V):
        if comp[u] == -1:
            q = deque([u])
            comp[u] = cid_comp
            while q:
                curr = q.popleft()
                for d in range(4):
                    v = nxt[d][curr]
                    if comp[v] == -1:
                        comp[v] = cid_comp
                        q.append(v)
            cid_comp += 1

    disjuntos = len({comp[r] for r in robots}) == len(robots)

    start = tuple(robots) if disjuntos else tuple(sorted(robots))
    h0 = max(dist[u] for u in start)
    pq = [(h0, h0, 0, start)]
    mejor_g = {start: 0}

    while pq:
        f, h, g, state = heapq.heappop(pq)
        if g > mejor_g[state]:
            continue
        if h == 0:
            return g

        ng = g + 1
        if disjuntos:
            for d in range(4):
                nd = nxt[d]
                ns = tuple(nd[u] for u in state)
                if ng < mejor_g.get(ns, 10**9):
                    mejor_g[ns] = ng
                    nh = max(dist[u] for u in ns)
                    heapq.heappush(pq, (ng + nh, nh, ng, ns))
        else:
            for d, (dr, dc) in enumerate(DIRECCIONES):
                nd = nxt[d]
                ordenados = sorted(state, key=lambda u: -(id_rc[u][0] * dr + id_rc[u][1] * dc))
                ocupados = set(state)
                nuevos = []
                for u in ordenados:
                    v = nd[u]
                    if v != u and v not in ocupados:
                        ocupados.remove(u)
                        ocupados.add(v)
                        nuevos.append(v)
                    else:
                        nuevos.append(u)
                ns = tuple(sorted(nuevos))
                if ng < mejor_g.get(ns, 10**9):
                    mejor_g[ns] = ng
                    nh = max(dist[u] for u in ns)
                    heapq.heappush(pq, (ng + nh, nh, ng, ns))

    return None


with open("input.txt") as f:
    bloques = [b.strip().splitlines() for b in f.read().strip().split("\n\n") if b.strip()]

producto = 1
for idx, mapa in enumerate(bloques, 1):
    pasos = resolver_region(mapa)
    print(f"Región {idx}: {pasos} instrucciones")
    producto *= pasos

print("Producto total:", producto)
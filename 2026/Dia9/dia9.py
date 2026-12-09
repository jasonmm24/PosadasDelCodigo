# A cada dirección le guardo su vecina y la dirección que debe conectar.
DIRECCIONES = {
    'N': (-1, 0, 'S'),
    'S': (1, 0, 'N'),
    'W': (0, -1, 'E'),
    'E': (0, 1, 'W'),
}

CONEXIONES = {
    '|': frozenset({'N', 'S'}),
    '-': frozenset({'W', 'E'}),
    'F': frozenset({'S', 'E'}),
    '7': frozenset({'S', 'W'}),
    'L': frozenset({'N', 'E'}),
    'J': frozenset({'N', 'W'}),
}

PISTA_POR_CONEXION = {v: k for k, v in CONEXIONES.items()}

TIEMPO_BASE = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

with open("input.txt") as f:
    mapa = [list(linea.strip()) for linea in f if linea.strip()]

filas, columnas = len(mapa), len(mapa[0])

# Vuelvo a recorrer el mapa: una pista nueva puede aclarar la de al lado.
cambio = True
while cambio:
    cambio = False
    for r in range(filas):
        for c in range(columnas):
            if mapa[r][c] != '.':
                continue

            necesarias = set()
            prohibidas = set()

            for d, (dr, dc, opuesto) in DIRECCIONES.items():
                nr, nc = r + dr, c + dc
                if not (0 <= nr < filas and 0 <= nc < columnas) or mapa[nr][nc] == '#':
                    prohibidas.add(d)
                elif mapa[nr][nc] in CONEXIONES:
                    if opuesto in CONEXIONES[mapa[nr][nc]]:
                        necesarias.add(d)
                    else:
                        prohibidas.add(d)

            if len(necesarias) == 2:
                mapa[r][c] = PISTA_POR_CONEXION[frozenset(necesarias)]
                cambio = True
            elif len(prohibidas) == 2:
                restantes = frozenset(DIRECCIONES.keys()) - prohibidas
                mapa[r][c] = PISTA_POR_CONEXION[restantes]
                cambio = True

# Las pistas que no pude deducir no se incluyen en el costo.
total = 0
for r in range(filas):
    for c in range(columnas):
        pista = mapa[r][c]
        if pista in TIEMPO_BASE:
            factor = 1 + r + 1000 * c
            total += TIEMPO_BASE[pista] * factor

print("Tiempo total:", total)
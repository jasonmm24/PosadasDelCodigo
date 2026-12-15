# Las reglas son distintas para cada lado de una pista.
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

PISTA = {v: k for k, v in CONEXIONES.items()}

TIEMPO_BASE = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

with open("input.txt") as archivo:
    mapa = [list(linea.strip()) for linea in archivo if linea.strip()]

filas, columnas = len(mapa), len(mapa[0])

# Las pistas nuevas pueden volver a aclarar vecinas ya revisadas.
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
                mapa[r][c] = PISTA[frozenset(necesarias)]
                cambio = True
            elif len(prohibidas) == 2:
                restantes = frozenset(DIRECCIONES.keys()) - prohibidas
                mapa[r][c] = PISTA[restantes]
                cambio = True

# Si una celda no quedó resuelta, no suma al total.
total = 0
for r in range(filas):
    for c in range(columnas):
        pista = mapa[r][c]
        if pista in TIEMPO_BASE:
            factor = 1 + r + 1000 * c
            total += TIEMPO_BASE[pista] * factor

print(total)
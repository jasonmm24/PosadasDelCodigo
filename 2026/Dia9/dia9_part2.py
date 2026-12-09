import sys

sys.setrecursionlimit(10000)

# Dirección, movimiento y conexión opuesta en la celda vecina.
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

id_celda = {}
celdas = []
for r in range(filas):
    for c in range(columnas):
        if mapa[r][c] != '#':
            id_celda[(r, c)] = len(celdas)
            celdas.append((r, c))

num_celdas = len(celdas)

# Reviso solo derecha y abajo para no guardar dos veces la misma unión.
aristas = []
id_arista = {}
aristas_celda = [[] for _ in range(num_celdas)]

for celda, (r, c) in enumerate(celdas):
    for dr, dc in [(0, 1), (1, 0)]:
        nr, nc = r + dr, c + dc
        if (nr, nc) in id_celda:
            vecina = id_celda[(nr, nc)]
            num_arista = len(aristas)
            aristas.append((celda, vecina))
            id_arista[(celda, vecina)] = num_arista
            id_arista[(vecina, celda)] = num_arista
            aristas_celda[celda].append(num_arista)
            aristas_celda[vecina].append(num_arista)

num_aristas = len(aristas)

# Una conexión puede estar puesta (1), descartada (-1) o pendiente (0).
pendientes_iniciales = []
for celda, (r, c) in enumerate(celdas):
    pista = mapa[r][c]
    if pista in CONEXIONES:
        conexiones = CONEXIONES[pista]
        for d, (dr, dc, _) in DIRECCIONES.items():
            nr, nc = r + dr, c + dc
            if (nr, nc) in id_celda:
                num_arista = id_arista[(celda, id_celda[(nr, nc)])]
                pendientes_iniciales.append((num_arista, 1 if d in conexiones else -1))

def propagar(estado, pendientes):
    """Aplica lo que ya se sabe y corta si alguna regla no se puede cumplir."""
    estado = estado[:]
    conectadas = [0] * num_celdas
    descartadas = [0] * num_celdas
    # Guardo los extremos de cada camino para notar si se cierra demasiado pronto.
    otro_extremo = list(range(num_celdas))
    tamano_camino = [1] * num_celdas

    for num_arista, valor in enumerate(estado):
        celda_a, celda_b = aristas[num_arista]
        if valor == 1:
            conectadas[celda_a] += 1
            conectadas[celda_b] += 1
            if otro_extremo[celda_a] == celda_b:
                if tamano_camino[celda_a] != num_celdas:
                    return None
            else:
                fin_a, fin_b = otro_extremo[celda_a], otro_extremo[celda_b]
                nuevo_tamano = tamano_camino[celda_a] + tamano_camino[celda_b]
                otro_extremo[fin_a], otro_extremo[fin_b] = fin_b, fin_a
                tamano_camino[fin_a] = tamano_camino[fin_b] = nuevo_tamano
        elif valor == -1:
            descartadas[celda_a] += 1
            descartadas[celda_b] += 1

    cola = list(pendientes)
    por_revisar = set(range(num_celdas))

    while cola or por_revisar:
        while cola:
            num_arista, valor = cola.pop()
            if estado[num_arista] == valor:
                continue
            if estado[num_arista] != 0:
                return None
            estado[num_arista] = valor
            celda_a, celda_b = aristas[num_arista]

            if valor == 1:
                conectadas[celda_a] += 1
                conectadas[celda_b] += 1
                if conectadas[celda_a] > 2 or conectadas[celda_b] > 2:
                    return None
                # Si quedan celdas fuera, cerrar aquí formaría un circuito aparte.
                if otro_extremo[celda_a] == celda_b:
                    if tamano_camino[celda_a] != num_celdas:
                        return None
                else:
                    fin_a, fin_b = otro_extremo[celda_a], otro_extremo[celda_b]
                    nuevo_tamano = tamano_camino[celda_a] + tamano_camino[celda_b]
                    otro_extremo[fin_a], otro_extremo[fin_b] = fin_b, fin_a
                    tamano_camino[fin_a] = tamano_camino[fin_b] = nuevo_tamano
                    if 2 < nuevo_tamano < num_celdas and (fin_a, fin_b) in id_arista:
                        id_cierre = id_arista[(fin_a, fin_b)]
                        if estado[id_cierre] == 1:
                            return None
                        if estado[id_cierre] == 0:
                            cola.append((id_cierre, -1))
            else:
                descartadas[celda_a] += 1
                descartadas[celda_b] += 1
                if (len(aristas_celda[celda_a]) - descartadas[celda_a] < 2
                        or len(aristas_celda[celda_b]) - descartadas[celda_b] < 2):
                    return None

            por_revisar.add(celda_a)
            por_revisar.add(celda_b)

        if por_revisar:
            celda = por_revisar.pop()
            grado = len(aristas_celda[celda])
            if conectadas[celda] > 2 or grado - descartadas[celda] < 2:
                return None
            if conectadas[celda] == 2:
                for num_arista in aristas_celda[celda]:
                    if estado[num_arista] == 0:
                        cola.append((num_arista, -1))
            elif grado - descartadas[celda] == 2:
                for num_arista in aristas_celda[celda]:
                    if estado[num_arista] == 0:
                        cola.append((num_arista, 1))

    return estado

def buscar(estado):
    """Prueba una unión pendiente y se devuelve si lleva a un callejón sin salida."""
    id_elegida = next((i for i in range(num_aristas) if estado[i] == 0), -1)
    if id_elegida == -1:
        return estado

    for valor in (1, -1):
        nuevo_estado = propagar(estado, [(id_elegida, valor)])
        if nuevo_estado is not None:
            resultado = buscar(nuevo_estado)
            if resultado is not None:
                return resultado
    return None

estado_inicial = propagar([0] * num_aristas, pendientes_iniciales)
solucion = buscar(estado_inicial)

if solucion is None:
    print("No se encontró solución.")
else:
    # Ya con las uniones decididas, recupero la pieza de cada celda.
    total = 0
    for celda, (r, c) in enumerate(celdas):
        conexiones = set()
        for d, (dr, dc, _) in DIRECCIONES.items():
            nr, nc = r + dr, c + dc
            if (nr, nc) in id_celda:
                num_arista = id_arista[(celda, id_celda[(nr, nc)])]
                if solucion[num_arista] == 1:
                    conexiones.add(d)
        pista = PISTA_POR_CONEXION[frozenset(conexiones)]
        mapa[r][c] = pista
        total += TIEMPO_BASE[pista] * (1 + r + 1000 * c)

    print("Tiempo total:", total)
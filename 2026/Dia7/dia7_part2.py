import re
from fractions import Fraction

pos = {}
desde = []
medios = []

with open("input.txt") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if not linea:
            continue

        m = re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", linea)
        if m:
            pos[m.group(1)] = (
                int(m.group(2)), int(m.group(3))
            )
            continue

        m = re.match(
            r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", linea
        )
        if m:
            desde.append((
                m.group(1), int(m.group(2)),
                int(m.group(3)), m.group(4)
            ))
            continue

        m = re.match(
            r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", linea
        )
        if m:
            medios.append((
                m.group(1), m.group(2), m.group(3)
            ))

cambio = True
while cambio:
    cambio = False
    for nombre, dx, dy, base in desde:
        if base in pos and nombre not in pos:
            pos[nombre] = (pos[base][0] + dx, pos[base][1] + dy)
            cambio = True
        elif nombre in pos and base not in pos:
            pos[base] = (pos[nombre][0] - dx, pos[nombre][1] - dy)
            cambio = True

    for medio, a, b in medios:
        if a in pos and b in pos and medio not in pos:
            pos[medio] = (
                (pos[a][0] + pos[b][0]) // 2,
                (pos[a][1] + pos[b][1]) // 2,
            )
            cambio = True
        elif medio in pos and a in pos and b not in pos:
            pos[b] = (
                2 * pos[medio][0] - pos[a][0],
                2 * pos[medio][1] - pos[a][1],
            )
            cambio = True
        elif medio in pos and b in pos and a not in pos:
            pos[a] = (
                2 * pos[medio][0] - pos[b][0],
                2 * pos[medio][1] - pos[b][1],
            )
            cambio = True

if "X" in pos:
    print(f"{pos['X'][0]},{pos['X'][1]}")
else:
    def resolver_eje(eje):
        ecuaciones = []
        for nombre, coord in pos.items():
            ecuaciones.append(({nombre: 1}, coord[eje]))
        for nombre, dx, dy, base in desde:
            cambio = dx if eje == 0 else dy
            ecuaciones.append(({nombre: 1, base: -1}, cambio))
        for medio, a, b in medios:
            ecuaciones.append(({medio: 2, a: -1, b: -1}, 0))

        vecinos = {}
        for coeficientes, _ in ecuaciones:
            nombres = list(coeficientes)
            for nombre in nombres:
                vecinos.setdefault(nombre, set()).update(nombres)

        conectadas, pendientes = set(), ["X"]
        while pendientes:
            nombre = pendientes.pop()
            if nombre not in conectadas:
                conectadas.add(nombre)
                pendientes.extend(vecinos.get(nombre, set()) - conectadas)

        variables = sorted(conectadas)
        indices = {nombre: i for i, nombre in enumerate(variables)}
        cantidad = len(variables)

        matriz = []
        for coeficientes, resultado in ecuaciones:
            if any(nombre in conectadas for nombre in coeficientes):
                fila = [Fraction(0)] * (cantidad + 1)
                for nombre, coeficiente in coeficientes.items():
                    fila[indices[nombre]] += Fraction(coeficiente)
                fila[cantidad] = Fraction(resultado)
                matriz.append(fila)

        # Las fracciones evitan redondear las coordenadas durante Gauss.
        fila_pivote = 0
        for columna in range(cantidad):
            pivote = next(
                (i for i in range(fila_pivote, len(matriz)) if matriz[i][columna] != 0),
                None
            )
            if pivote is None:
                continue
            matriz[fila_pivote], matriz[pivote] = matriz[pivote], matriz[fila_pivote]
            valor_pivote = matriz[fila_pivote][columna]
            matriz[fila_pivote] = [valor / valor_pivote for valor in matriz[fila_pivote]]
            for i in range(len(matriz)):
                if i != fila_pivote and matriz[i][columna] != 0:
                    factor = matriz[i][columna]
                    matriz[i] = [
                        matriz[i][j] - factor * matriz[fila_pivote][j]
                        for j in range(cantidad + 1)
                    ]
            fila_pivote += 1

        indice_x = indices["X"]
        for fila in matriz:
            if fila[indice_x] == 1 and all(
                fila[j] == 0 for j in range(cantidad) if j != indice_x
            ):
                return fila[cantidad]
        return None

    x = resolver_eje(0)
    y = resolver_eje(1)
    print(f"{x},{y}")
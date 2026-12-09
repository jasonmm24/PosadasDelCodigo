import re
from fractions import Fraction

posiciones = {}
reglas_desde = []
reglas_medio = []

with open("input.txt") as f:
    for linea in f:
        linea = linea.strip()
        if not linea:
            continue

        coincidencia = re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", linea)
        if coincidencia:
            posiciones[coincidencia.group(1)] = (
                int(coincidencia.group(2)), int(coincidencia.group(3))
            )
            continue

        coincidencia = re.match(
            r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", linea
        )
        if coincidencia:
            reglas_desde.append((
                coincidencia.group(1), int(coincidencia.group(2)),
                int(coincidencia.group(3)), coincidencia.group(4)
            ))
            continue

        coincidencia = re.match(
            r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", linea
        )
        if coincidencia:
            reglas_medio.append((
                coincidencia.group(1), coincidencia.group(2), coincidencia.group(3)
            ))

cambio = True
while cambio:
    cambio = False
    for nombre, dx, dy, base in reglas_desde:
        if base in posiciones and nombre not in posiciones:
            posiciones[nombre] = (posiciones[base][0] + dx, posiciones[base][1] + dy)
            cambio = True
        elif nombre in posiciones and base not in posiciones:
            posiciones[base] = (posiciones[nombre][0] - dx, posiciones[nombre][1] - dy)
            cambio = True

    for medio, extremo_a, extremo_b in reglas_medio:
        if extremo_a in posiciones and extremo_b in posiciones and medio not in posiciones:
            posiciones[medio] = (
                (posiciones[extremo_a][0] + posiciones[extremo_b][0]) // 2,
                (posiciones[extremo_a][1] + posiciones[extremo_b][1]) // 2,
            )
            cambio = True
        elif medio in posiciones and extremo_a in posiciones and extremo_b not in posiciones:
            posiciones[extremo_b] = (
                2 * posiciones[medio][0] - posiciones[extremo_a][0],
                2 * posiciones[medio][1] - posiciones[extremo_a][1],
            )
            cambio = True
        elif medio in posiciones and extremo_b in posiciones and extremo_a not in posiciones:
            posiciones[extremo_a] = (
                2 * posiciones[medio][0] - posiciones[extremo_b][0],
                2 * posiciones[medio][1] - posiciones[extremo_b][1],
            )
            cambio = True

if "X" in posiciones:
    print(f"Coordenadas de X: {posiciones['X'][0]},{posiciones['X'][1]}")
else:
    def resolver_eje(eje):
        """Resuelve un eje a la vez; las reglas de x e y son independientes."""
        ecuaciones = []
        for nombre, coord in posiciones.items():
            ecuaciones.append(({nombre: 1}, coord[eje]))
        for nombre, dx, dy, base in reglas_desde:
            cambio = dx if eje == 0 else dy
            ecuaciones.append(({nombre: 1, base: -1}, cambio))
        for medio, extremo_a, extremo_b in reglas_medio:
            ecuaciones.append(({medio: 2, extremo_a: -1, extremo_b: -1}, 0))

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
    print(f"Coordenadas de X (Gauss): {x},{y}")
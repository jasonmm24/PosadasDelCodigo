"""Dia 7, parte dos.

Propaga primero todas las posiciones conocidas. Si aun faltan valores, construye
ecuaciones lineales para cada eje y las resuelve mediante eliminacion de Gauss.
"""

import re
from fractions import Fraction

conocidos = {}
reglas_from = []
reglas_between = []

with open("input.txt") as f:
    for linea in f:
        linea = linea.strip()
        if not linea:
            continue
        if m := re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", linea):
            conocidos[m.group(1)] = (int(m.group(2)), int(m.group(3)))
        elif m := re.match(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", linea):
            reglas_from.append((m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)))
        elif m := re.match(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", linea):
            reglas_between.append((m.group(1), m.group(2), m.group(3)))

cambio = True
while cambio:
    cambio = False
    for y_nom, dx, dy, x_nom in reglas_from:
        if x_nom in conocidos and y_nom not in conocidos:
            conocidos[y_nom] = (conocidos[x_nom][0] + dx, conocidos[x_nom][1] + dy)
            cambio = True
        elif y_nom in conocidos and x_nom not in conocidos:
            conocidos[x_nom] = (conocidos[y_nom][0] - dx, conocidos[y_nom][1] - dy)
            cambio = True

    for z_nom, x_nom, y_nom in reglas_between:
        if x_nom in conocidos and y_nom in conocidos and z_nom not in conocidos:
            conocidos[z_nom] = (
                (conocidos[x_nom][0] + conocidos[y_nom][0]) // 2,
                (conocidos[x_nom][1] + conocidos[y_nom][1]) // 2,
            )
            cambio = True
        elif z_nom in conocidos and x_nom in conocidos and y_nom not in conocidos:
            conocidos[y_nom] = (
                2 * conocidos[z_nom][0] - conocidos[x_nom][0],
                2 * conocidos[z_nom][1] - conocidos[x_nom][1],
            )
            cambio = True
        elif z_nom in conocidos and y_nom in conocidos and x_nom not in conocidos:
            conocidos[x_nom] = (
                2 * conocidos[z_nom][0] - conocidos[y_nom][0],
                2 * conocidos[z_nom][1] - conocidos[y_nom][1],
            )
            cambio = True

if "X" in conocidos:
    print(f"Coordenadas de X: {conocidos['X'][0]},{conocidos['X'][1]}")
else:
    def resolver_eje(eje):
        ecs = []
        for nom, val in conocidos.items():
            ecs.append(({nom: 1}, val[eje]))
        for y_nom, dx, dy, x_nom in reglas_from:
            d = dx if eje == 0 else dy
            ecs.append(({y_nom: 1, x_nom: -1}, d))
        for z_nom, x_nom, y_nom in reglas_between:
            ecs.append(({z_nom: 2, x_nom: -1, y_nom: -1}, 0))

        adj = {}
        for coefs, _ in ecs:
            vs = list(coefs.keys())
            for v in vs:
                adj.setdefault(v, set()).update(vs)

        comp, pila = set(), ["X"]
        while pila:
            u = pila.pop()
            if u not in comp:
                comp.add(u)
                pila.extend(adj.get(u, set()) - comp)

        vars_lista = sorted(comp)
        idx = {v: i for i, v in enumerate(vars_lista)}
        n = len(vars_lista)

        mat = []
        for coefs, rhs in ecs:
            if any(v in comp for v in coefs):
                fila = [Fraction(0)] * (n + 1)
                for v, c in coefs.items():
                    fila[idx[v]] += Fraction(c)
                fila[n] = Fraction(rhs)
                mat.append(fila)

        r = 0
        for c in range(n):
            pivote = next((i for i in range(r, len(mat)) if mat[i][c] != 0), None)
            if pivote is None:
                continue
            mat[r], mat[pivote] = mat[pivote], mat[r]
            pv = mat[r][c]
            mat[r] = [v / pv for v in mat[r]]
            for i in range(len(mat)):
                if i != r and mat[i][c] != 0:
                    f = mat[i][c]
                    mat[i] = [mat[i][j] - f * mat[r][j] for j in range(n + 1)]
            r += 1

        ix = idx["X"]
        for fila in mat:
            if fila[ix] == 1 and all(fila[j] == 0 for j in range(n) if j != ix):
                return fila[n]
        return None

    x_val = resolver_eje(0)
    y_val = resolver_eje(1)
    print(f"Coordenadas de X (Gauss): {x_val},{y_val}")
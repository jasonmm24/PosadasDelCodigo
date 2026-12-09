"""Dia 7, parte uno.

Analiza las reglas de entrada y las convierte en relaciones nombradas.
Resolver usa recursividad con memoizacion para encadenar dependencias.
"""

import re
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)

reglas = {}

with open("input.txt") as f:
    for linea in f:
        linea = linea.strip()
        if not linea:
            continue
        if m := re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", linea):
            reglas[m.group(1)] = ("at", int(m.group(2)), int(m.group(3)))
        elif m := re.match(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", linea):
            reglas[m.group(1)] = ("from", int(m.group(2)), int(m.group(3)), m.group(4))
        elif m := re.match(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", linea):
            reglas[m.group(1)] = ("between", m.group(2), m.group(3))

@lru_cache(maxsize=None)
def resolver(nombre):
    regla = reglas[nombre]
    tipo = regla[0]
    
    if tipo == "at":
        return regla[1], regla[2]
    elif tipo == "from":
        dx, dy, base = regla[1], regla[2], regla[3]
        bx, by = resolver(base)
        return bx + dx, by + dy
    elif tipo == "between":
        x1, y1 = resolver(regla[1])
        x2, y2 = resolver(regla[2])
        return (x1 + x2) // 2, (y1 + y2) // 2

x, y = resolver("SHOVEL")
print(f"SHOVEL: {x},{y}")
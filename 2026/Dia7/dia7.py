import re
import sys
from functools import lru_cache

sys.setrecursionlimit(10000)

reglas = {}

with open("input.txt") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if not linea:
            continue
        m = re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", linea)
        if m:
            reglas[m.group(1)] = (
                "at", int(m.group(2)), int(m.group(3))
            )
            continue

        m = re.match(
            r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", linea
        )
        if m:
            reglas[m.group(1)] = (
                "from", int(m.group(2)), int(m.group(3)),
                m.group(4)
            )
            continue

        m = re.match(
            r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", linea
        )
        if m:
            reglas[m.group(1)] = (
                "between", m.group(2), m.group(3)
            )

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
        x_a, y_a = resolver(regla[1])
        x_b, y_b = resolver(regla[2])
        return (x_a + x_b) // 2, (y_a + y_b) // 2

x, y = resolver("SHOVEL")
print(f"{x},{y}")
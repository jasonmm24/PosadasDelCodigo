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
        coincidencia = re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", linea)
        if coincidencia:
            reglas[coincidencia.group(1)] = (
                "at", int(coincidencia.group(2)), int(coincidencia.group(3))
            )
            continue

        coincidencia = re.match(
            r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", linea
        )
        if coincidencia:
            reglas[coincidencia.group(1)] = (
                "from", int(coincidencia.group(2)), int(coincidencia.group(3)),
                coincidencia.group(4)
            )
            continue

        coincidencia = re.match(
            r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", linea
        )
        if coincidencia:
            reglas[coincidencia.group(1)] = (
                "between", coincidencia.group(2), coincidencia.group(3)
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
print(f"SHOVEL: {x},{y}")
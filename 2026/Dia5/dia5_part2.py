"""Dia 5, parte dos.

Realiza una busqueda en anchura sobre los valores de la pantalla. Cada valor
se procesa una sola vez, y no se siguen valores mayores que cuatro digitos.
"""

import re
from collections import deque

def aplicar_boton(val, boton):
    if boton == "oct":
        return int(oct(val)[2:])
    elif boton == "bksp":
        return val // 10
    elif boton.startswith("*"):
        return val * int(boton[1:])
    elif boton.startswith("/"):
        return val // int(boton[1:])
    elif "->" in boton:
        a, b = boton.split("->")
        return int(str(val).replace(a, b))
    else:
        return int(boton) if val == 0 else int(str(val) + boton)

with open("input.txt") as f:
    botones = re.findall(r'\[([^\]]+)\]', f.read())

visitados = {0}
cola = deque([0])

while cola:
    val = cola.popleft()
    for b in botones:
        nuevo = aplicar_boton(val, b)
        if nuevo <= 9999 and nuevo not in visitados:
            visitados.add(nuevo)
            cola.append(nuevo)

print("Total:", sum(visitados))
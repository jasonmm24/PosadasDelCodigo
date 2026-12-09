"""Dia 5, parte uno.

Mantiene dos conjuntos: todos los valores alcanzables y los nuevos valores
obtenidos en la pulsacion anterior. Se exploran exactamente tres pulsaciones.
"""

import re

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

alcanzables = {0}
actuales = {0}

for _ in range(3):
    siguientes = set()
    for val in actuales:
        for b in botones:
            siguientes.add(aplicar_boton(val, b))
    alcanzables.update(siguientes)
    actuales = siguientes

print("Total:", sum(alcanzables))
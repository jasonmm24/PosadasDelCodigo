import re
from collections import deque

def aplicar_boton(numero, boton):
    """Devuelve el resultado de pulsar este botón."""
    if boton == "oct":
        return int(oct(numero)[2:])
    elif boton == "bksp":
        return numero // 10
    elif boton.startswith("*"):
        return numero * int(boton[1:])
    elif boton.startswith("/"):
        return numero // int(boton[1:])
    elif "->" in boton:
        origen, destino = boton.split("->")
        return int(str(numero).replace(origen, destino))
    else:
        return int(boton) if numero == 0 else int(str(numero) + boton)

with open("input.txt") as f:
    botones = re.findall(r'\[([^\]]+)\]', f.read())

visitados = {0}
cola = deque([0])

while cola:
    numero = cola.popleft()
    for boton in botones:
        nuevo = aplicar_boton(numero, boton)
        if nuevo <= 9999 and nuevo not in visitados:
            visitados.add(nuevo)
            cola.append(nuevo)

print("Total:", sum(visitados))
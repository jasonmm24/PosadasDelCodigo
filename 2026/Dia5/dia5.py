import re

def aplicar_boton(numero, boton):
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

alcanzables = {0}
actuales = {0}

for _ in range(3):
    nuevos = set()
    for numero in actuales:
        for boton in botones:
            nuevos.add(aplicar_boton(numero, boton))
    alcanzables.update(nuevos)
    actuales = nuevos

print("Total:", sum(alcanzables))
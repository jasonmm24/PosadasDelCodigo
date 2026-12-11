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

vistos = {0}
capa = {0}

for _ in range(3):
    sig = set()
    for numero in capa:
        for boton in botones:
            sig.add(aplicar_boton(numero, boton))
    vistos.update(sig)
    capa = sig

print(sum(vistos))
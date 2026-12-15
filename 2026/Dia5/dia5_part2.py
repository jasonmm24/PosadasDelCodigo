import re
from collections import deque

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


def recorrer_numeros():
    with open("input.txt") as archivo:
        botones = re.findall(r"\[([^\]]+)\]", archivo.read())

    visitados = {0}
    cola = deque([0])
    while cola:
        numero = cola.popleft()
        for boton in botones:
            nuevo = aplicar_boton(numero, boton)
            if nuevo <= 9999 and nuevo not in visitados:
                visitados.add(nuevo)
                cola.append(nuevo)
    return sum(visitados)


if __name__ == "__main__":
    print(recorrer_numeros())
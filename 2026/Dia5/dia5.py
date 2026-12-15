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


def explorar():
    with open("input.txt") as archivo:
        botones = re.findall(r"\[([^\]]+)\]", archivo.read())

    alcanzados = {0}
    frontera = {0}
    for _ in range(3):
        siguiente = {
            aplicar_boton(numero, boton)
            for numero in frontera
            for boton in botones
        }
        alcanzados |= siguiente
        frontera = siguiente
    return sum(alcanzados)


if __name__ == "__main__":
    print(explorar())
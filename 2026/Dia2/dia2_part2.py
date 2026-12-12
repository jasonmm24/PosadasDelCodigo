RUEDA = ("r", "o", "y", "g", "b", "v")
ORDEN_OPTIMO = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}


def recorrer_en_grupos():
    with open("input.txt") as archivo:
        colores = archivo.read().strip()

    posicion = 0
    movimientos = 0
    for color in sorted(colores, key=ORDEN_OPTIMO.get):
        while True:
            posicion = (posicion + 1) % len(RUEDA)
            movimientos += 1
            if RUEDA[posicion] == color:
                break
    return movimientos


if __name__ == "__main__":
    print(recorrer_en_grupos())
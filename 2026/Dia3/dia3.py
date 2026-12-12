def contar_cuadrados(mapa):
    cuadrados = 0
    alto = len(mapa)
    ancho = len(mapa[0])

    for fila in range(alto):
        for columna in range(ancho):
            if mapa[fila][columna] != "#":
                continue

            limite = min(alto - fila - 1, ancho - columna - 1)
            for lado in range(1, limite + 1):
                if (
                    mapa[fila][columna + lado] == "#"
                    and mapa[fila + lado][columna] == "#"
                    and mapa[fila + lado][columna + lado] == "#"
                ):
                    cuadrados += 1
    return cuadrados


if __name__ == "__main__":
    with open("input.txt") as archivo:
        plano = [linea.strip() for linea in archivo if linea.strip()]
    print(contar_cuadrados(plano))
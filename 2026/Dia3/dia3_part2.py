def contar_cuadrados_rotados(arboles):
    coincidencias = 0
    for r1, c1 in arboles:
        for r2, c2 in arboles:
            if (r1, c1) == (r2, c2):
                continue
            dr = r2 - r1
            dc = c2 - c1
            if (r2 - dc, c2 + dr) in arboles and (r1 - dc, c1 + dr) in arboles:
                coincidencias += 1
    return coincidencias // 4


if __name__ == "__main__":
    with open("input.txt") as archivo:
        mapa = [linea.strip() for linea in archivo if linea.strip()]
    arboles = {
        (fila, columna)
        for fila, linea in enumerate(mapa)
        for columna, celda in enumerate(linea)
        if celda == "#"
    }
    print(contar_cuadrados_rotados(arboles))
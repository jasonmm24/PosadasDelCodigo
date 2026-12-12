def periodo_minimo(codigo):
    largo = len(codigo)
    for periodo in range(1, largo + 1):
        valido = True
        for inicio in range(periodo):
            colores = {color for color in codigo[inicio::periodo] if color != '?'}
            if len(colores) > 1:
                valido = False
                break
        if valido:
            return periodo
    return largo


if __name__ == "__main__":
    with open("input.txt") as archivo:
        barras = [linea.strip() for linea in archivo if linea.strip()]
    print(sum(periodo_minimo(barra) for barra in barras))
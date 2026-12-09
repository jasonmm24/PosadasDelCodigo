def periodo_minimo(codigo):
    largo = len(codigo)
    for periodo in range(1, largo + 1):
        valido = True
        for inicio in range(periodo):
            # Si el período sirve, estas posiciones se imprimen con el mismo color.
            colores = {color for color in codigo[inicio::periodo] if color != '?'}
            if len(colores) > 1:
                valido = False
                break
        if valido:
            return periodo
    return largo

with open("input.txt") as f:
    lineas = [linea.strip() for linea in f if linea.strip()]

total = sum(periodo_minimo(linea) for linea in lineas)
print("Total:", total)
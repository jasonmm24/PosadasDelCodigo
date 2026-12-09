"""Dia 4, parte uno.

Prueba cada longitud como posible periodo del codigo. Un periodo es valido
cuando todas las posiciones conocidas asociadas a la misma fase son iguales.
"""

def periodo_minimo(codigo):
    n = len(codigo)
    for p in range(1, n + 1):
        valido = True
        for inicio in range(p):
            colores = {c for c in codigo[inicio::p] if c != '?'}
            if len(colores) > 1:
                valido = False
                break
        if valido:
            return p
    return n

with open("input.txt") as f:
    lineas = [linea.strip() for linea in f if linea.strip()]

total = sum(periodo_minimo(linea) for linea in lineas)
print("Total:", total)
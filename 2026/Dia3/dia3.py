"""Dia 3, parte uno.

Recorre cada celda como una posible esquina superior izquierda. Para cada
distancia valida verifica las otras tres esquinas de un cuadrado alineado.
"""

with open("input.txt") as archivo:
    mapa = [linea.strip() for linea in archivo if linea.strip()]

filas = len(mapa)
cols = len(mapa[0])
cuadrados = 0

for r in range(filas):
    for c in range(cols):
        if mapa[r][c] != '#':
            continue
        
# Limita el tamano para que las esquinas no se salgan del mapa.
        max_d = min(filas - 1 - r, cols - 1 - c)
        
        for d in range(1, max_d + 1):
            if (mapa[r][c + d] == '#' and
                mapa[r + d][c] == '#' and
                mapa[r + d][c + d] == '#'):
                cuadrados += 1

print("Total:", cuadrados)
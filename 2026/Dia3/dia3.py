with open("input.txt") as archivo:
    mapa = [linea.strip() for linea in archivo if linea.strip()]

filas = len(mapa)
columnas = len(mapa[0])
total = 0

for r in range(filas):
    for c in range(columnas):
        if mapa[r][c] != '#':
            continue
        
        # Desde aquí, un cuadrado más grande ya se saldría del mapa.
        max_d = min(filas - 1 - r, columnas - 1 - c)
        
        for lado in range(1, max_d + 1):
            if (mapa[r][c + lado] == '#' and
                mapa[r + lado][c] == '#' and
                mapa[r + lado][c + lado] == '#'):
                total += 1

print("Total:", total)
with open("input.txt") as f:
    mapa = [linea.strip() for linea in f if linea.strip()]

arboles = {
    (r, c)
    for r, linea in enumerate(mapa)
    for c, ch in enumerate(linea)
    if ch == '#'
}

total = 0
for r1, c1 in arboles:
    for r2, c2 in arboles:
        if r1 == r2 and c1 == c2:
            continue
        dr = r2 - r1
        dc = c2 - c1
        # Giro el vector para comprobar dónde caerían las otras dos esquinas.
        if (r2 - dc, c2 + dr) in arboles and (r1 - dc, c1 + dr) in arboles:
            total += 1

print("Total:", total // 4)
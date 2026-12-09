"""Dia 4, parte dos.

Concatena todas las lineas y aplica el mismo criterio de periodo sobre el
codigo completo, conservando solo las posiciones donde se conoce el color.
"""

def periodo_minimo(code):
    n = len(code)
    conocidos = [(i, c) for i, c in enumerate(code) if c != '?']
    
    for p in range(1, n + 1):
        patron = {}
        valido = True
        for i, c in conocidos:
            r = i % p
            if r in patron:
                if patron[r] != c:
                    valido = False
                    break
            else:
                patron[r] = c
        if valido:
            return p
    return n

with open("input.txt") as f:
    barras = "".join(f.read().split())

print("Minimo:", periodo_minimo(barras))
def periodo_minimo(codigo):
    largo = len(codigo)
    conocidos = [(pos, color) for pos, color in enumerate(codigo) if color != '?']
    
    for periodo in range(1, largo + 1):
        patron = {}
        valido = True
        for pos, color in conocidos:
            lugar = pos % periodo
            if lugar in patron:
                if patron[lugar] != color:
                    valido = False
                    break
            else:
                patron[lugar] = color
        if valido:
            return periodo
    return largo

with open("input.txt") as f:
    barras = "".join(f.read().split())

print("Minimo:", periodo_minimo(barras))
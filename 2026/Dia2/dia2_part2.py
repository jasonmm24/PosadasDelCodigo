colores = ['r', 'o', 'y', 'g', 'b', 'v']
prioridad = ['r', 'v', 'b', 'g', 'y', 'o']

with open("input.txt") as f:
    instr = f.read().strip()

orden = sorted(instr, key=lambda color: prioridad.index(color))

pos = 0
total = 0

for color in orden:
    while True:
        pos += 1
        total += 1
        
        if pos == 6:
            pos = 0
            
        if colores[pos] == color:
            break

print(total)
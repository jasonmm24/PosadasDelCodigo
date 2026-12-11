colores = ['r', 'o', 'y', 'g', 'b', 'v']

with open("input.txt") as f:
    instr = f.read().strip()
pos = 0
total = 0

for color in instr:
    while True:
        pos += 1
        total += 1
        
        if pos == 6:
            pos = 0
            
        if colores[pos] == color:
            break

print(total)
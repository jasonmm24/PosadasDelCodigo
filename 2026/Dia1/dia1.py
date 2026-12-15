from collections import Counter as count

with open("input.txt") as f:
    numeros = [int(line.strip()) for line in f if line.strip()]

cuentas = count(numeros)
masfrecuentes = cuentas.most_common(3)
menosfrecuentes = cuentas.most_common()[:-4:-1]

resultado1 = masfrecuentes[0][0] * masfrecuentes[1][0] * masfrecuentes[2][0]
resultado2 = menosfrecuentes[0][0] * menosfrecuentes[1][0] * menosfrecuentes[2][0]

print(resultado1)
print(resultado2)
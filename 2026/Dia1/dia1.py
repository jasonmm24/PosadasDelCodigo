from collections import Counter

with open("input.txt") as f:
    numeros = [int(line.strip()) for line in f if line.strip()]

conteos = Counter(numeros)
mas_comunes = conteos.most_common(3)

resultado1 = mas_comunes[0][0] * mas_comunes[1][0] * mas_comunes[2][0]

print("Tres más frecuentes:", mas_comunes)
print("Resultado 1:", resultado1)

# Con la lista completa, los menos frecuentes quedan al final.
menos_comunes = conteos.most_common()[-3:]
resultado2 = menos_comunes[0][0] * menos_comunes[1][0] * menos_comunes[2][0]

print("Tres menos frecuentes:", menos_comunes)
print("Resultado 2:", resultado2)
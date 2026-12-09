"""Solucion del Dia 1.

La entrada contiene un identificador numerico por linea. Se contabiliza la
frecuencia de cada valor para resolver las dos partes del desafio.
"""
from collections import Counter

# El filtro evita fallos si existe una linea en blanco al final del archivo.
with open("input.txt") as f:
    numeros = [int(line.strip()) for line in f if line.strip()]

# Counter conserva pares (identificador, frecuencia); most_common(3) toma
# los tres valores con mayor frecuencia.
top3 = Counter(numeros).most_common(3)

# Los elementos son tuplas, por eso se accede al identificador mediante [0].
resultado1 = top3[0][0] * top3[1][0] * top3[2][0]

print("Top 3:", top3)
print("Resultado 1:", resultado1)

# most_common() devuelve primero los mas frecuentes, asi que los ultimos
# elementos corresponden a los identificadores con menor frecuencia.
ultimos_3 = Counter(numeros).most_common()[-3:]
resultado2 = ultimos_3[0][0] * ultimos_3[1][0] * ultimos_3[2][0]

print("ultimos 3:", ultimos_3)
print("Resultado 2:", resultado2)
"""Dia 8, parte dos.

En lugar de construir la cadena completa, retrocede desde una posicion hasta
hallar el indice original en la semilla que produjo ese caracter.
"""

import math
import re

with open("input.txt") as f:
    texto = f.read()

seed = re.search(r"Seed:\s*(\S+)", texto).group(1)
start = int(re.search(r"Password start:\s*(\d+)", texto).group(1))
length = int(re.search(r"Password length:\s*(\d+)", texto).group(1))

def obtener_letra(seed, idx):
    L = len(seed)
    while idx >= L:
        rem = idx - L
        N = (1 + math.isqrt(1 + 8 * rem)) // 2
        inicio_N = L + (N - 1) * N // 2
        k = idx - inicio_N
        idx = 2 * N - 2 - k
    return seed[idx]

nuevo_start = start + 100_000_000_000_000
password = "".join(
    obtener_letra(seed, nuevo_start - 1 + offset)
    for offset in range(length)
)

print("Nuevo Password:", password)
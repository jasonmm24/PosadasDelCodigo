"""Dia 8, parte uno.

Construye la cadena ampliada por bloques. Cada bloque toma el tramo definido
por el numero de paso y lo agrega al final en orden inverso.
"""

import re

with open("input.txt") as f:
    texto = f.read()

seed = re.search(r"Seed:\s*(\S+)", texto).group(1)
start = int(re.search(r"Password start:\s*(\d+)", texto).group(1))
length = int(re.search(r"Password length:\s*(\d+)", texto).group(1))

s = list(seed)
objetivo = start - 1 + length
n = 1

while len(s) < objetivo:
    bloque = s[n - 1 : 2 * n - 1]
    s.extend(reversed(bloque))
    n += 1

password = "".join(s[start - 1 : objetivo])
print("Password:", password)
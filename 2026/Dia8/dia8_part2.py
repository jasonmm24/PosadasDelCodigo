import math
import re

with open("input.txt") as f:
    texto = f.read()

semilla = re.search(r"Seed:\s*(\S+)", texto).group(1)
inicio = int(re.search(r"Password start:\s*(\d+)", texto).group(1))
largo = int(re.search(r"Password length:\s*(\d+)", texto).group(1))

def obtener_letra(semilla, indice):
    """Vuelve de bloque en bloque hasta caer dentro de la semilla."""
    largo_semilla = len(semilla)
    while indice >= largo_semilla:
        resto = indice - largo_semilla
        # Los bloques añadidos miden 1, 2, 3...; esta suma ubica el bloque.
        paso = (1 + math.isqrt(1 + 8 * resto)) // 2
        inicio_paso = largo_semilla + (paso - 1) * paso // 2
        lugar = indice - inicio_paso
        indice = 2 * paso - 2 - lugar
    return semilla[indice]

inicio_nuevo = inicio + 100_000_000_000_000
password = "".join(
    obtener_letra(semilla, inicio_nuevo - 1 + offset)
    for offset in range(largo)
)

print("Contraseña nueva:", password)
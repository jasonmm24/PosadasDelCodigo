import math
import re

def obtener_letra(semilla, indice):
    n_semilla = len(semilla)
    while indice >= n_semilla:
        resto = indice - n_semilla
        # Los bloques añadidos miden 1, 2, 3...; esta suma ubica el bloque.
        paso = (1 + math.isqrt(1 + 8 * resto)) // 2
        inicio_paso = n_semilla + (paso - 1) * paso // 2
        lugar = indice - inicio_paso
        indice = 2 * paso - 2 - lugar
    return semilla[indice]


def generar_password():
    with open("input.txt") as archivo:
        texto = archivo.read()

    semilla = re.search(r"Seed:\s*(\S+)", texto).group(1)
    inicio = int(re.search(r"Password start:\s*(\d+)", texto).group(1))
    largo = int(re.search(r"Password length:\s*(\d+)", texto).group(1))
    inicio += 100_000_000_000_000
    return "".join(
        obtener_letra(semilla, inicio - 1 + offset)
        for offset in range(largo)
    )


if __name__ == "__main__":
    print(generar_password())
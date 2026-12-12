import re


def generar_password():
    with open("input.txt") as archivo:
        texto = archivo.read()

    semilla = re.search(r"Seed:\s*(\S+)", texto).group(1)
    inicio = int(re.search(r"Password start:\s*(\d+)", texto).group(1))
    largo = int(re.search(r"Password length:\s*(\d+)", texto).group(1))

    cadena = list(semilla)
    fin = inicio - 1 + largo
    bloque = 1
    while len(cadena) < fin:
        fragmento = cadena[bloque - 1 : 2 * bloque - 1]
        cadena.extend(reversed(fragmento))
        bloque += 1
    return "".join(cadena[inicio - 1 : fin])


if __name__ == "__main__":
    print(generar_password())
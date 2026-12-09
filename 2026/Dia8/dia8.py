import re

with open("input.txt") as f:
    texto = f.read()

semilla = re.search(r"Seed:\s*(\S+)", texto).group(1)
inicio = int(re.search(r"Password start:\s*(\d+)", texto).group(1))
largo = int(re.search(r"Password length:\s*(\d+)", texto).group(1))

cadena = list(semilla)
fin = inicio - 1 + largo
paso = 1

# Los bloques crecen de uno en uno y se agregan al revés.
while len(cadena) < fin:
    bloque = cadena[paso - 1 : 2 * paso - 1]
    cadena.extend(reversed(bloque))
    paso += 1

password = "".join(cadena[inicio - 1 : fin])
print("Contraseña:", password)
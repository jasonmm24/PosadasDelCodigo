from collections import Counter


def resolver():
    with open("input.txt") as archivo:
        numeros = [int(linea) for linea in archivo if linea.strip()]

    cuentas = Counter(numeros)
    frecuentes = cuentas.most_common(3)
    escasos = sorted(cuentas, key=cuentas.get)[:3]

    mas_usados = frecuentes[0][0] * frecuentes[1][0] * frecuentes[2][0]
    menos_usados = escasos[0] * escasos[1] * escasos[2]
    return mas_usados, menos_usados


if __name__ == "__main__":
    primera, segunda = resolver()
    print(primera)
    print(segunda)
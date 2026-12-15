import re

def ejecutar():
    with open("input.txt") as archivo:
        instrucciones = [linea.strip() for linea in archivo if linea.strip()]

    acumulador = 2026
    for linea in instrucciones:
        operacion = linea
        if " if " in linea:
            operacion, condicion = linea.split(" if ")
            operador, limite = re.match(
                r"acc\s*([<>])\s*(-?\d+)", condicion.strip()
            ).groups()
            limite = int(limite)
            if operador == "<" and not acumulador < limite:
                continue
            if operador == ">" and not acumulador > limite:
                continue

        suma = re.match(r"acc\s*=\s*acc\s*\+\s*(-?\d+)", operacion.strip())
        if suma:
            acumulador += int(suma.group(1))
            continue

        resta = re.match(r"acc\s*=\s*(-?\d+)\s*-\s*acc", operacion.strip())
        if resta:
            acumulador = int(resta.group(1)) - acumulador
            continue
        raise ValueError(f"Instrucción desconocida: {linea}")
    return acumulador


if __name__ == "__main__":
    print(ejecutar())
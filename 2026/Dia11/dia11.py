import re

with open("input.txt") as archivo:
    prog = [linea.strip() for linea in archivo if linea.strip()]

acc = 2026

for linea in prog:
    if " if " in linea:
        inst, cond = linea.split(" if ")
        op, limite = re.match(
            r"acc\s*([<>])\s*(-?\d+)", cond.strip()
        ).groups()
        limite = int(limite)
        if op == "<" and not acc < limite:
            continue
        if op == ">" and not acc > limite:
            continue
    else:
        inst = linea

    m = re.match(r"acc\s*=\s*acc\s*\+\s*(-?\d+)", inst.strip())
    if m:
        acc += int(m.group(1))
        continue

    m = re.match(r"acc\s*=\s*(-?\d+)\s*-\s*acc", inst.strip())
    if m:
        acc = int(m.group(1)) - acc
        continue

    raise ValueError(f"Instrucción desconocida: {linea}")

print(acc)
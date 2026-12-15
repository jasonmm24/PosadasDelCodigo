import re

def unir(rangos):
    if not rangos:
        return []
    rangos.sort()
    res = [rangos[0]]
    for l, r in rangos[1:]:
        if l <= res[-1][1] + 1:
            res[-1] = (res[-1][0], max(res[-1][1], r))
        else:
            res.append((l, r))
    return res

def recortar(rangos, minimo, maximo):
    res = []
    for l, r in rangos:
        nl = max(l, minimo) if minimo is not None else l
        nr = min(r, maximo) if maximo is not None else r
        if nl <= nr:
            res.append((nl, nr))
    return res

prog = []
with open("input.txt") as f:
    for linea in f:
        linea = linea.strip()
        if not linea:
            continue
        cond = None
        if " if " in linea:
            inst, texto_cond = linea.split(" if ")
            op, y = re.match(r"acc\s*([<>])\s*(-?\d+)", texto_cond.strip()).groups()
            cond = (op, int(y))
        else:
            inst = linea

        inst = inst.strip()
        if m := re.match(r"acc\s*=\s*acc\s*\+\s*(-?\d+)", inst):
            prog.append(("add", int(m.group(1)), cond))
        elif m := re.match(r"acc\s*=\s*(-?\d+)\s*-\s*acc", inst):
            prog.append(("sub", int(m.group(1)), cond))
        else:
            raise ValueError(f"Instrucción desconocida: {linea}")

# Recorro el programa al revés desde el resultado que quiero obtener.
rangos = [(2026, 2026)]

for tipo, x, cond in reversed(prog):
    if tipo == "add":
        antes = [(l - x, r - x) for l, r in rangos]
    else:  # sub: x - acc in [l, r]  <=>  acc in [x - r, x - l]
        antes = [(x - r, x - l) for l, r in rangos]

    if cond is None:
        rangos = unir(antes)
    else:
        op, y = cond
        if op == "<":
            rama_si = recortar(antes, None, y - 1)
            rama_no = recortar(rangos, y, None)
        else:
            rama_si = recortar(antes, y + 1, None)
            rama_no = recortar(rangos, None, y)
        rangos = unir(rama_si + rama_no)

total = sum(r - l + 1 for l, r in rangos)
print(total)
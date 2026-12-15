RUEDA = ("r", "o", "y", "g", "b", "v")


def recorrer():
    with open("input.txt") as archivo:
        objetivo = archivo.read().strip()

    rueda_actual = 0
    pulsaciones = 0
    for siguiente in objetivo:
        while True:
            rueda_actual = (rueda_actual + 1) % len(RUEDA)
            pulsaciones += 1
            if RUEDA[rueda_actual] == siguiente:
                break
    return pulsaciones


if __name__ == "__main__":
    print(recorrer())
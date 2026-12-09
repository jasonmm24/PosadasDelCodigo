"""Dia 2, parte uno.

Simula el recorrido del robot sobre una secuencia circular de seis colores.
Cada instruccion avanza hasta encontrar el siguiente waypoint indicado.
"""

patron = ['r', 'o', 'y', 'g', 'b', 'v']

with open("input.txt") as f:
    secuencia = f.read().strip()
posicion = 0
pasos_totales = 0

# Cada letra de la entrada representa el siguiente color que debe encontrar.
for color_objetivo in secuencia:
    while True:
        posicion += 1
        pasos_totales += 1
        
        # Al salir del final de la secuencia, el recorrido vuelve al inicio.
        if posicion == 6:
            posicion = 0
            
        if patron[posicion] == color_objetivo:
            break

print("Pasos totales:", pasos_totales)
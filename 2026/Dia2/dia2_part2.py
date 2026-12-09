"""Dia 2, parte dos.

Reordena las instrucciones por el recorrido que deben producir. La lista
orden_max contiene los colores de mayor a menor distancia desde cada posicion.
"""

patron = ['r', 'o', 'y', 'g', 'b', 'v']
orden_max = ['r', 'v', 'b', 'g', 'y', 'o']

with open("input.txt") as f:
    secuencia = f.read().strip()

# sorted conserva todas las instrucciones y las clasifica segun su prioridad.
secuencia_ordenada = sorted(secuencia, key=lambda x: orden_max.index(x))

posicion = 0
pasos_totales = 0

for color_objetivo in secuencia_ordenada:
    while True:
        posicion += 1
        pasos_totales += 1
        
        if posicion == 6:
            posicion = 0
            
        if patron[posicion] == color_objetivo:
            break

print("Pasos totales:", pasos_totales)
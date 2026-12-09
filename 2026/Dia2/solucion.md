# Día 2: siguiendo los colores

Los colores forman una rueda de seis posiciones. Uso `pos` para recordar
dónde está el robot, empezando en el rojo.

En la primera parte voy avanzando una posición hasta encontrar el color
pedido. Cuando llego a `v`, vuelvo a `r`. Como cada movimiento cuenta, voy
sumando uno a `total`.

En la segunda parte ordené las instrucciones según una prioridad distinta y
después hice el mismo recorrido. No cambié las instrucciones, solo el orden
en que las procesé.

El cálculo es bastante directo: al llegar a 6 pongo `pos` otra vez en 0.
Las versiones están en [dia2.py](dia2.py) y
[dia2_part2.py](dia2_part2.py).

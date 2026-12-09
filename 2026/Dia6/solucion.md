# Día 6: luces conectadas

El archivo describe qué luces están conectadas. Como no tiene dirección,
guardé cada conexión en los dos sentidos dentro de un grafo.

Luego utilicé BFS para medir distancias. Es útil aquí porque el recorrido
sigue las conexiones reales y no los saltos entre números.

En la primera parte busqué las esquinas de la cuadrícula. Como tienen dos
vecinos, me quedé con las luces cuyo grado es 2 y calculé las distancias desde
cada una. La raíz cuadrada del número de luces me dio el tamaño del lado.

La segunda parte reconstruyó el tablero usando las distancias desde dos
esquinas opuestas. Esta reconstrucción puede quedar girada o reflejada, así
que probé las ocho posiciones posibles y alineé las luces 1, 2 y 3 con sus
coordenadas conocidas.

Cuando las tres coincidían, ya sabía qué orientación usar y dónde estaba la
luz 2026.

El código está en [dia6.py](dia6.py) y [dia6_part2.py](dia6_part2.py).

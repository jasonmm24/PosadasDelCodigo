# Día 7: siguiendo ubicaciones

Las reglas hablaban de posiciones absolutas, desplazamientos y puntos medios.
Lo primero fue leer cada línea y convertirla en una regla fácil de consultar.

En la primera parte `resolver()` sigue esas reglas hasta encontrar coordenadas
concretas. Si la ubicación viene como desplazamiento, suma `dx, dy` al punto
base. Si viene como punto medio, promedia los extremos.

Uso memoización porque una ubicación puede aparecer varias veces y no quiero
repetir el cálculo.

Para la segunda parte resolví primero todas las reglas que podía calcular
directamente. Las demás las convertí en ecuaciones separadas para `x` e `y`,
pero solo conservé las variables conectadas con `X`.

Al final usé eliminación de Gauss. Empleé fracciones para que las divisiones
no redondearan una coordenada antes de terminar.

Las implementaciones están en [dia7.py](dia7.py) y
[dia7_part2.py](dia7_part2.py).

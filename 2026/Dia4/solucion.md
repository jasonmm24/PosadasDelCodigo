# Día 4: buscando el período

La impresora imprime repetidamente un patrón corto. Para comprobar si una
longitud `p` puede ser el período, agrupé las posiciones con el mismo resto
al dividirlas entre `p`. Los `?` no obligan a ningún color.

Por ejemplo, con `p = 3`, las posiciones 0, 3, 6... deben coincidir. Lo mismo
para 1, 4, 7... y para 2, 5, 8...

En la primera parte probé esa comprobación para cada línea y sumé el período
mínimo encontrado. En la segunda junté las líneas y apliqué la misma idea al
código completo.

Esta solución está en [dia4.py](dia4.py) y
[dia4_part2.py](dia4_part2.py).

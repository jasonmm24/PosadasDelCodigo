# Día 8: reconstruyendo una contraseña

Cada paso toma una parte de la cadena, la invierte y la añade al final. En la
primera parte construí la cadena hasta cubrir el tramo pedido.

Tuve que acordarme de que el enunciado cuenta desde 1 y Python desde 0. Por
eso resto uno antes de cortar el texto.

En la segunda parte no tenía sentido construir toda la cadena: la posición
podía ser enorme. `obtener_letra()` averigua a qué bloque pertenece y calcula
qué índice tenía en la cadena anterior. Repito ese retroceso hasta que el
índice cae dentro de la semilla.

Los bloques tienen tamaños 1, 2, 3... Así que después de `n` pasos se han
añadido:

```text
1 + 2 + ... + n = n(n + 1) / 2
```

Esa suma permite encontrar el bloque sin generar los anteriores. Dentro del
bloque, si el lugar local es `k`, el índice original es `2n - 2 - k`.

Usé `math.isqrt` para trabajar con la raíz entera y evitar problemas de
redondeo en índices grandes.

Las soluciones están en [dia8.py](dia8.py) y
[dia8_part2.py](dia8_part2.py).

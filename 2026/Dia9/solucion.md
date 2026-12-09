# Día 9: pistas y circuitos

Representé las pistas con direcciones: norte, sur, este y oeste. Cada pista
que aparece dañada debe acabar teniendo dos conexiones.

En la primera parte fui mirando las celdas vacías y sus vecinos. Un borde, un
obstáculo o una pista que no apuntaba hacia la celda descartaba una dirección.
Cuando quedaban exactamente dos posibilidades, podía rellenar la forma.

Vuelvo a recorrer el mapa porque resolver una pista puede ayudar a resolver las
de al lado. Al final sumé el costo de las pistas conocidas usando su tiempo
base y su posición en el tablero.

Para la segunda parte fui un poco más allá: traté cada unión posible como una
arista que podía estar presente, ausente o pendiente. Primero propagó las
deducciones simples y descarté las que dejaban una celda sin dos conexiones.

Cuando ya no había deducciones claras, probé una conexión y continué hasta
encontrar una contradicción o una solución válida. Al resolver todas las
aristas reconstruí el símbolo de cada celda.

El costo usa:

```text
factor = 1 + fila + 1000 * columna
costo = tiempo_base * factor
```

El código está en [dia9.py](dia9.py) y [dia9_part2.py](dia9_part2.py).

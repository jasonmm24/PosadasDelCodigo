# Día 12: Taller imposible

El tren llega al taller de Santa. Los elfos necesitan llevar los suministros
al departamento de recepción, pero el taller utiliza tecnología que deforma
el espacio. El plano describe tipos de habitación que pueden desplegarse en
dos formas.

Una habitación puede usarse en modo recursivo: su primer diagrama contiene
nombres de otras habitaciones y funciona como una plantilla. También puede
desplegarse en modo mundano: su segundo diagrama es una cuadrícula de `#`
(pared) y `.` (pasillo), con una puerta en cada lado exterior.

En el ejemplo, la habitación `T` es recursiva. Al reemplazar cada nombre por
su habitación mundana, el plano inicial de 5x5 se convierte en una cuadrícula
de 25x25:

```text
##.####.####.####.####.##
###.##..####..###..####.#
..#....#....#....#....#..
#.#####..##..###..###.###
...
```

Puedes entrar por cualquier casilla vacía de la columna izquierda y salir por
cualquier casilla vacía de la columna derecha. Solo puedes subir, bajar,
izquierda o derecha. Cada paso cuenta uno.

## Parte uno

Después de una expansión recursiva en el ejemplo queda una cuadrícula de
125x125. Para ese mapa, el camino más corto desde la puerta izquierda hasta
la derecha ocupa `19472200` pasos.

En realidad, el taller necesita ocho expansiones recursivas desde una
implantación inicial de `T`. El plano final termina siendo una cuadrícula de
9765625x9765625 antes de entrar.

Encuentra el camino más corto desde cualquier casilla vacía de la izquierda
hasta cualquier casilla vacía de la derecha.

**Respuesta:** `990240950358056`

## Parte dos

Las dos partes forman el final del calendario. El Taller y todos los elfos
terminan sus entregas y no queda ningún rompecabezas adicional que resolver.

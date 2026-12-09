# Día 9: Salón de helados tranquilo

Los elfos no necesitan suministros de esta heladería: solo querían detenerse
por un helado. Al llegar, descubren que la máquina de helado suave está rota.
Tomas un destornillador y abres la máquina para revisar su placa electrónica.

La placa está organizada como una cuadrícula. Cada posición contiene uno de
estos símbolos:

| Símbolo | Significado |
| --- | --- |
| `#` | Obstáculo. No puede haber una pista en esta posición. |
| `.` | Pista dañada: se sabe que había una pista, pero no cuál era su forma. |
| `\|` | Pista vertical; conecta con las posiciones de arriba y abajo. |
| `-` | Pista horizontal; conecta con las posiciones izquierda y derecha. |
| `F` | Esquina que conecta hacia abajo y hacia la derecha. |
| `7` | Esquina que conecta hacia abajo y hacia la izquierda. |
| `L` | Esquina que conecta hacia arriba y hacia la derecha. |
| `J` | Esquina que conecta hacia arriba y hacia la izquierda. |

Cada pista debe conectarse exactamente en dos direcciones. No hay uniones en
forma de T. Usa esta regla, los obstáculos y las conexiones visibles para
deducir las formas que faltan.

## Parte uno

En el siguiente ejemplo, algunas pistas dañadas se pueden deducir de forma
directa:

```text
...#..
......
F...F.
L..7..
......
...#..
```

La posición de la esquina superior izquierda debe ser `F`: no tiene una pista
arriba ni a la izquierda. Del mismo modo, la posición justo a la izquierda del
obstáculo superior debe ser `7`. Al deducir las conexiones entre pistas, el
tablero parcialmente reparado queda así:

```text
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
```

Cada tipo de pista tiene un tiempo base de impresión:

| Pista | Microsegundos |
| --- | ---: |
| `\|` | 2 |
| `-` | 3 |
| `F` | 5 |
| `7` | 7 |
| `L` | 11 |
| `J` | 13 |

El tiempo real de cada posición es su tiempo base multiplicado por el factor
de posición:

```text
factor = 1 + fila + 1000 * columna
```

Las filas y columnas comienzan en cero. Por ejemplo, la posición inferior
derecha de un tablero de 26 filas y 3 columnas tiene factor `2026`. Si allí
hubiera una pista `J`, imprimirla tomaría `13 * 2026 = 26338` microsegundos.

Suma el tiempo de impresión de todas las pistas visibles y de todas las pistas
dañadas cuya forma se pueda deducir. No cuentes obstáculos ni pistas dañadas
que sigan sin resolverse.

El primer ejemplo anterior toma `290521` microsegundos. Este tablero pequeño
toma `50104` microsegundos:

```text
F-7
|#|
L-J
```

Este tablero más grande, una vez deducidas tantas pistas como sea posible,
toma `1853455` microsegundos:

```text
Tablero original:             Tablero parcialmente reparado:
..........                    F7F-.....7
.|.F..|...                    |||F..|L..
..|....-..                    ..||FJL-..
...L.F-..J                    ...LJF-..J
L...#...-.                    L..7#L..-7
.....-...|                    F..JF-.F7|
..7#L..|..                    |F7#L..|||
|.........                    |||F...JLJ
..||..-.-.                    ||||..---7
..........                    LJLJL----J
```

¿Cuántos microsegundos tomaría imprimir el tablero parcialmente reparado de
la máquina de helado?

**Respuesta:** `7949369805`

## Parte dos

Todavía quedan pistas dañadas sin resolver. Al revisar el otro lado de la
placa, descubres que la máquina solo funcionará si todas las pistas forman un
único circuito conectado y cerrado.

El primer tablero de ejemplo se puede completar así:

```text
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ
```

Su impresión tomaría `662985` microsegundos.

El tablero grande de ejemplo se puede completar así:

```text
F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J
```

Su impresión tomaría `2663193` microsegundos.

Deduce la forma de todas las pistas dañadas para que formen un único circuito
cerrado. ¿Cuánto tiempo tomaría imprimir el tablero completo?

**Respuesta:** `8699156735`

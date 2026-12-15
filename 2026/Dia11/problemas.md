# Día 11: Almacén enorme

El tren llega a un gran almacén. Los elfos necesitan encontrar la copia
impresa oficial de pi, que está registrada como el artículo número `2026`.

El software de logística se perdió temporalmente, pero se recuperó una copia
que contiene instrucciones para una computadora con un solo registro llamado
`acc`.

Solo existen dos operaciones:

- `acc = acc + X`: suma `X` al acumulador.
- `acc = X - acc`: resta el acumulador a `X`.

Una instrucción puede incluir una condición:

- `if acc < Y`: ejecuta la operación solo si `acc` es menor que `Y`.
- `if acc > Y`: ejecuta la operación solo si `acc` es mayor que `Y`.

Por ejemplo, si `acc` empieza en `90`, esta instrucción cambia el valor a
`100`:

```text
acc = acc + 10 if acc < 100
```

La misma instrucción aplicada otra vez no haría ningún cambio, porque `100`
ya no es menor que `100`.

## Parte uno

El almacén tiene este programa de ejemplo:

```text
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
```

Para encontrar un artículo se inicializa `acc` con su número. En el ejemplo,
usar `2026` devuelve el ID de ubicación `3545`.

Ahora ejecuta el programa real con el acumulador inicializado en `2026`.
¿Qué ID de ubicación devuelve?

**Respuesta:** `35083925`

## Parte dos

El manual aclara que el software funciona al revés: recibe un ID de ubicación
y devuelve el número del artículo almacenado. El acumulador puede tomar valores
negativos y no tiene límites.

En el ejemplo anterior hay `40` IDs de ubicación que producen el artículo
`2026`. Algunos son `412`, `415`, `416`, `421`, `422` y `507`.

La pregunta es: ¿cuántos ID de ubicación producen exactamente `2026` al
ejecutar el programa real?

**Respuesta:** `133742684096692`

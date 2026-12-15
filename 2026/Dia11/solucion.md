# Día 11: interpretar el programa al derecho y al revés

Las instrucciones tienen dos partes: una operación sobre el acumulador y una
condición opcional. La primera parte puede evaluar el programa como lo haría
la computadora.

Leí cada línea, separé la operación de la condición y revisé si esa condición
permitía ejecutar la operación. Las sumas cambian `acc` directamente. Para
`acc = X - acc`, guardé `X - acc` como el nuevo valor.

Empecé el acumulador en `2026`, recorrí las instrucciones de arriba a abajo y
al final imprimí el valor que quedó.

La segunda parte no tiene sentido si se prueba cada entero posible por fuerza
bruta. Hay muchos. En su lugar, comencé con el resultado deseado
`2026` y recorrí las instrucciones desde la última hasta la primera.

Al sumar `X`, un resultado posible `r` solo pudo venir de `r - X`. Para
`acc = X - acc`, la operación al revés invierte ambos extremos:
si `X - acc` debía quedar entre `l` y `r`, el valor anterior estaba entre
`X - r` y `X - l`.

Las condiciones también se pueden invertir. Una instrucción con
`if acc < Y` tiene dos caminos:

- la operación se ejecutó si el valor anterior era menor que `Y`;
- no ocurrió nada si el valor anterior era mayor o igual que `Y`.

Con `if acc > Y` las ramas son la opuesta.

Guardo todos esos valores posibles como intervalos enteros, los junto cuando
se tocan o se enciman y los llevo hacia atrás por todo el programa. Al final,
sumo `derecha - izquierda + 1` para contar los valores incluidos.

Usé intervalos porque funcionan con cantidades negativas y con rangos enormes,
sin depender de una búsqueda que recorra cada ubicación posible.

# Día 10: Extensión helada

El tren se detiene junto a un lago congelado. Sobre el hielo hay varias regiones
donde trabajan grupos de robots para recoger cristales de tiempo.

Antes de recoger los cristales, todos los robots de una región deben estar
seguros en refugios protegidos. La entrada contiene varios mapas separados por
líneas en blanco.

Cada mapa utiliza estos símbolos:

| Símbolo | Significado |
| --- | --- |
| `#` | Cristal o pared |
| `.` | Camino |
| `@` | Posición inicial de un robot |
| `S` | Refugio |

Los robots solo pueden caminar por caminos y refugios. Nunca pueden entrar en
un cristal y dos robots no pueden ocupar la misma casilla al mismo tiempo.

## Parte uno

Puedes mover cualquier robot individualmente. Para cada región, encuentra el
menor número de movimientos necesarios para colocar todos los robots en
refugios distintos.

En el primer ejemplo hay tres robots y tres refugios. La respuesta mínima es
`28` movimientos. Los dos siguientes ejemplos requieren `36` y `48` movimientos.
Al multiplicar los tres resultados se obtiene `48384`.

Para la entrada real hay cinco regiones. Para cada región se calcula su mínimo
y se multiplican esos cinco valores.

**Respuesta:** `52201304064`

## Parte dos

En modo transmisión solo puedes enviar una instrucción a todos los robots del
grupo: arriba, abajo, izquierda o derecha.

Si un robot puede moverse en esa dirección, lo hace; si no puede, permanece
donde está. Un robot que ya llegó a un refugio puede salir de él si recibe una
dirección disponible. Al terminar todos los robots deben ocupar refugios
distintos al mismo tiempo.

Para el primer ejemplo, la región se puede resolver en `21` instrucciones.
Una secuencia posible es:

```text
RRRRDLLLLDDDDRRUURRDD
```

En el segundo ejemplo se necesitan `16` instrucciones y en el tercero `34`.

Para la entrada real, calcula el mínimo de cada región y multiplica los
resultados.

**Respuesta:** `1094862744`

# Día 10: robots sobre el hielo

Cada mapa va por separado y, cuando termino de resolverlos todos, multiplico
los resultados.

Para la primera parte calculé la distancia de cada robot a cada refugio con
BFS. Después armé una tabla de costos: cada fila representa un robot y cada
columna un refugio. La función `costo_minimo_asignacion()` busca qué refugio
darle a cada robot, sin repetir refugios, para que la suma de pasos sea lo más
baja posible. No basta con mandar a cada robot a su refugio más cercano,
porque dos robots podrían elegir el mismo.

En mi entrada las regiones dieron `56`, `108`, `76`, `156` y `728`. Su
producto es `52201304064`. La solución está en [dia10.py](dia10.py).

La segunda parte fue distinta porque una sola instrucción mueve a todos los
robots a la vez. Guardé sus posiciones como un estado y probé los cuatro
movimientos posibles. Si dos robots terminarían en la misma casilla, ese
estado no sirve.

Usé A* para buscar la secuencia más corta. Antes calculé con BFS la distancia
de cada casilla al refugio más cercano; la mayor de esas distancias para los
robots sirve como una estimación de los pasos que faltan.

También revisé si los robots empiezan en componentes separadas. En ese caso
no pueden chocar entre sí y puedo mantener sus posiciones en el mismo orden.
Si comparten componente, reviso los movimientos en orden para respetar las
casillas que quedan ocupadas.

Obtuve `27`, `23`, `36`, `94` y `521` instrucciones para las cinco regiones.
El producto es `1094862744`. El código está en
[dia10_part2.py](dia10_part2.py).

# Día 3: cuadrados en el bosque

El mapa lo traté como una matriz. Cada `#` es un árbol y cada `.` es terreno
vacío.

Para la primera parte tomé cada árbol como posible esquina superior izquierda
y probé los tamaños que cabían desde allí. Si las otras tres esquinas también
eran árboles, sumé un cuadrado.

En la parte girada elegí dos árboles como extremos de un lado y calculé el
vector que había entre ellos. Girarlo 90 grados da `(-dc, dr)`. Sumando ese
vector a los extremos aparecen los otros dos vértices.

El recorrido encuentra el mismo cuadrado varias veces, una vez por cada lado
que tomo como origen. Por eso dividí el resultado entre cuatro.

El código está en [dia3.py](dia3.py) y [dia3_part2.py](dia3_part2.py).

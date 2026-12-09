# Día 1: contando IDs

Primero pensé en contar repitiendo búsquedas sobre la lista, pero no hacía
falta. Con `Counter` consigo todas las frecuencias de una vez.

Para la parte uno tomé los tres pares con mayor frecuencia usando
`most_common(3)`. Solo necesito el ID de cada par, no su cantidad.

En la segunda parte reutilicé ese mismo conteo y cogí los tres últimos
elementos de `most_common()`. Como esa lista empieza por las frecuencias
más altas, los últimos corresponden a los IDs menos frecuentes.

No hay mucho más misterio aquí: contar, elegir tres números y multiplicarlos.
La solución está en [dia1.py](dia1.py).

# Día 12: resolver el taller sin desplegarlo entero

El plano final sería gigantesco: tendría 9.765.625 casillas por lado. No hace
falta construir esa cuadrícula completa para hallar el camino.

Primero resolví las distancias dentro de cada habitación mundana. Desde cada
puerta exterior se puede hacer BFS hasta las otras puertas para saber cuánto
cuesta cruzar una habitación sin volver a recorrer sus pasillos.

Después traté el plano recursivo como una cuadrícula de habitaciones. Al entrar
por una puerta, uso la tabla del nivel anterior para calcular cuánto cuesta
llegar a cada otra puerta. Voy probando primero las rutas que llevan menos
pasos y guardo el costo más bajo encontrado para cada puerta.

Cada expansión agrega un nivel. El nivel cero contiene las rutas mundanas.
Después de eso, cada nivel sustituye los nombres por las distancias calculadas
en el nivel anterior. Con nueve niveles llegué desde `W` hasta `E` sin desplegar
el mapa final completo.

La implementación está en [dia12.py](dia12.py). La respuesta fue
`990240950358056`.

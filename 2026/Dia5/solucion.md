# Día 5: probando botones

Lo primero fue sacar los botones que aparecen entre corchetes. Los puse todos
en `aplicar_boton()`, que tiene que encargarse de concatenar dígitos,
multiplicar, dividir, reemplazar, pasar a octal y borrar.

Para la primera parte empecé en 0. Cada ronda aplica todos los botones a los
números de la ronda anterior. Uso conjuntos para quitar resultados repetidos,
pero voy guardando por separado todo lo que aparece hasta tres pulsaciones.

En la segunda parte la pantalla tiene un límite de 9999. En lugar de probar
pulsaciones con una profundidad fija, recorrí los valores con una cola y
descarté los que ya no caben.

Una cosa importante: la división es entera. Si tengo 127 y pulso `/10`, obtengo
12, no 12.7. Para añadir un dígito paso temporalmente el número a texto.

Las dos versiones están en [dia5.py](dia5.py) y
[dia5_part2.py](dia5_part2.py).

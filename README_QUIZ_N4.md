SECCION I — Preguntas Te´oricas (4 puntos)
Responde en el README. Cada pregunta vale 0.67 puntos.

Nombre: Mateo Cepeda.
Banner ID: 00347631.

1. ¿Cuál es la diferencia entre print y return en una función?

(a) No hay diferencia, ambos devuelven el valor para usarlo después
(b) print muestra en pantalla pero no guarda el valor; return devuelve el valor para
guardarlo o reutilizarlo
(c) return muestra en pantalla; print devuelve el valor
(d) print solo funciona dentro de funciones; return funciona en cualquier parte

Respuesta: b.

 ¿Qué imprime el siguiente código?
def calcular (a , b =10):
  return a * b
resultado = calcular (5)
print(resultado)

(a) 5 
(b) 10
(c) 50 
(d) Error: falta un argumento

Respuesta: c.

3. ¿Qué sucede al ejecutar el siguiente código?
puntos = 100

def gastar () :
  puntos = puntos - 10
print ( puntos )

gastar ()

(a) Imprime 90
(b) Imprime 100
(c) Error: no se puede modificar una variable global sin usar global
(d) Imprime None

Respuesta: c.

4. ¿Cuál es la forma correcta de importar SOLO la función sqrt de la librería math?

(a) import math.sqrt 
(b) from math import sqrt
(c) import sqrt from math 
(d) from sqrt import math

Respuesta: b.

5. ¿Por qué NO se recomienda usar from math import*?

(a) Porque es más lento que import math
(b) Porque importa todas las funciones y puede causar conflictos de nombres con tu
código
(c) Porque solo funciona con la librería math
(d) Porque Python 3 ya no lo soporta

Respuesta: b.

6. ¿Cuál es la diferencia entre una librería estándar y una librería externa?

(a) Las estándar son gratuitas, las externas son de pago
(b) Las estándar ya vienen con Python, las externas se instalan con pip install
(c) Las estándar solo funcionan en Windows, las externas en cualquier sistema
(d) No hay diferencia, son lo mismo

Respuesta: b.
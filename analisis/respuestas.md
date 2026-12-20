# Preguntas del laboratorio

## Predicciones antes de ejecutar
Ejercicio 1
Cuenta 1: al depositar 50 (monto positivo), la función debe retornar True y su saldo pasará de 100 a 150
Cuenta 2: al intentar depositar -30 (monto no positivo), la función debe retornar False y su saldo permanecerá sin cambios en 250

Ejercicio 3
Partiendo de un saldo inicial de 500:
depositar(100) → retorna True, el saldo sube a 600.
retirar(200) → retorna True, el saldo baja a 400.
retirar(600) → retorna False por fondos insuficientes, muestra un mensaje de error y el saldo final se queda en 400.

Ejercicio 4
En el constructor se verifica si edad es menor que 0. Si lo es, el objeto no queda con un dato incoherente en memoria, se imprime un aviso y se inicializa self.edad en 0. De este modo se garantiza un estado válido sin interrumpir la ejecución del programa.




## ¿Cuál es la diferencia entre una clase y un objeto?
Una clase es un molde que define los atributos, métodos y comportamientos, mientras que un objeto es un modelo con su propio estado creado a partir de ese molde.

## ¿Qué significa `self`?
self es una referencia a la instancia sobre la que se ejecuta el método para leer y mutar sus propios atributos.

## Un error que detecté y cómo lo corregí
Corregí la edad negativa en Persona, ajustandola a 0, y la división entre cero al promediar listas vacías.

## Dudas para el jueves

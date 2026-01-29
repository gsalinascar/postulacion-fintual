# Postulacion Fintual Gustavo Salinas

## Modelación:
La modelación se hizo pensando en que las acciones (`Stock`) se mueven dentro de un mercado (`StockMarket`), y que en base a este se arman portafolios de inversión (`Portfolio`).
Dado que el mercado es uno solo, se modela este como un **Singleton**, que a su vez también funciona como una **Factory** de las stocks una vez se proporcionan los datos iniciales de cada una. Esto se hace para tener una única fuente de verdad de cual es el precio actual y "real" de las acciones, en lugar de duplicar este valor para cada portafolio.

Al construir cada portafolio se le deben indicar las acciones que lo componen (y en que cantidad), los pesos que debe tener cada una en el total, y el mercado en el que se basará para hacer las valuaciones <sup>1</sup>. 

## To do
- Testear los patrones (que no se creen varios singletons) y funcionalidades
- Añadir manejo de errores

## Consideraciones
- El método de actualizar precios de stocks fue dejado como público. En la realidad este podría ser invocado por un evento que siga el patrón **Observador**
- Deberia haber un deleter en el `StockMarket`, pero por el momento lo omitiremos. Para el `Portfolio` también podrían implementarse métodos para cambiar allocations y ver los holdings específicos.

## Mejoras posibles:
1. Para desacoplar la clase `Portfolio` de `StockMarket` podría implementarse una clase abstracta (por ejemplo, `Market`) de la cual `StockMarket`. Luego, `Portfolio` debería recibir como argumento un objeto cuya clase herede de esta clase abstracta. De esta forma, pueden usarse distintos mercados que sigan una interfaz (por ejemplo que tengan un método común que permita obtener sus activos o actualizar sus precios, pero con un nombre más descriptivo).

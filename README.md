# Postulacion Fintual Gustavo Salinas

## Modelación:
La modelación se hizo pensando en que las acciones (`Stock`) se mueven dentro de un mercado (`StockMarket`), y que en base a este se arman portafolios de inversión (`Portfolio`).
Dado que el mercado es uno solo, se modela este como un **Singleton**, que a su vez también funciona como una **Factory** de las stocks una vez se proporcionan los datos iniciales de cada una. Esto se hace para tener una única fuente de verdad de cual es el precio actual y "real" de las acciones, en lugar de duplicar este valor para cada portafolio.

Al construir cada portafolio se le deben indicar las acciones que lo componen (y en que cantidad), los pesos que debe tener cada una en el total, y el mercado en el que se basará para hacer las valuaciones (Revisar primer punto de [Mejoras posibles](#mejoras-posibles)). 


## Consideraciones
- El método de actualizar precios de stocks fue dejado como público. En la realidad este podría ser invocado por un evento que siga el patrón **Observador**
- Deberia haber un deleter en el `StockMarket`, pero por el momento lo omitiremos. Para el `Portfolio` también podrían implementarse métodos para cambiar allocations y ver los holdings específicos.


## Para correr los test
Las clases están listas para usarse. De cualquier forma, en el directorio `tests` se encuentran los tests de las funcionalidades y patrones utilizados. Los tests que ilustran el flujo principal de la tarea se pueden ver en la clase TestPortfolio.

Para ejecutar los tests es necesario tener la librería Pytest. A continuación se indica como instalar un ambiente virtual para correr los tests:

1. Crear el ambiente
```bash
    $ python -m venv .venv
```

2. Una vez creado el entorno, hay que iniciarlo.
```bash
    $ source .venv/bin/activate
```

3. Para instalar las dependencias (estando ya dentro del entorno)
```bash
    $ pip install -r requirements.txt
```

4. Los tests se pueden ejecutar desde el root con 
```bash
    $ pytest
```

5. Finalmente, si se desea salir del entorno, usar 
```bash
    $ deactivate
```

## Mejoras posibles:
1. Para desacoplar la clase `Portfolio` de `StockMarket` podría implementarse una clase abstracta (por ejemplo, `Market`) de la cual `StockMarket`. Luego, `Portfolio` debería recibir como argumento un objeto cuya clase herede de esta clase abstracta. De esta forma, pueden usarse distintos mercados que sigan una interfaz (por ejemplo que tengan un método común que permita obtener sus activos o actualizar sus precios, pero con un nombre más descriptivo).
2. Agregar un formatter
3. Agregar un pipeline CI/CD que permita correr los tests y formatter antes mencionados al pasar a la rama `main`.
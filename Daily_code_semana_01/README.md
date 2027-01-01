# Daily_code

Un tema al día, 1 hora diaria, 12 semanas. Tres lenguajes, uno a la vez:
**Python → Java → TypeScript**.

## Empezar

1. Abre `semana_01_python/dia_01_texto.py`.
2. Lee el tema y escribe tu código donde dice `raise NotImplementedError`.
3. Desde la carpeta `Daily_code`, revisa tu trabajo:

```
python revisar.py 1
```

Si `python` no funciona, prueba con `python3` o `py`. Necesitas Python 3.9 o
más nuevo y no hay que instalar nada más.

## La hora de práctica

| Minutos | Qué hacer |
|---|---|
| 10 | Rehacer de memoria un ejercicio de un día anterior |
| 10 | Leer el tema del día y correr el ejemplo |
| 30 | Resolver los ejercicios |
| 5 | Comparar con `soluciones/` |
| 5 | Escribir una línea en `BITACORA.md` |

## Reglas

- **Intenta 25 minutos antes de ver la solución.** Ese esfuerzo es el que
  hace que se te quede.
- **Si copias una solución, vuelve a escribirla al día siguiente sin verla.**
- **A una IA pídele pistas, no respuestas.** Por ejemplo: «dame una pista sin
  escribir el código».
- **Si faltas un día, sigue donde te quedaste.** Los días van por número, no
  por fecha, así que nunca vas atrasado.

## Hoja de ruta

### Fase 1: Python (semanas 1 a 4)

| Semana | Días 1 a 6, un tema por día | Día 7 |
|---|---|---|
| 1. Bases con soltura | Texto · Listas · Diccionarios · Conjuntos y tuplas · Funciones · Errores y archivos | Gestor de gastos |
| 2. Objetos | Clases · Métodos y propiedades · Herencia · Módulos · Generadores · Decoradores | Inventario de una tienda |
| 3. Herramientas de trabajo | Git · Entornos virtuales y pip · Pruebas con pytest · Anotaciones de tipos · CSV y JSON · Consumir una API | Reporte con datos de una API |
| 4. Algoritmos 1 | Big O · Búsqueda binaria · Dos punteros · Ventana deslizante · Pilas y colas · Ordenamiento | Simulacro de entrevista |

### Fase 2: Java (semanas 5 a 8)

| Semana | Días 1 a 6, un tema por día | Día 7 |
|---|---|---|
| 5. De Python a Java | Tipos y sintaxis · Strings · Arreglos y ArrayList · HashMap y HashSet · Métodos · Excepciones | Gestor de gastos en Java |
| 6. Objetos a fondo | Encapsulamiento · Herencia y polimorfismo · Interfaces · Genéricos · Enums y records · Streams y lambdas | Sistema de biblioteca |
| 7. Estructuras de datos | Listas ligadas · Recursión · Árboles binarios · BFS · DFS · Heaps | Salida de un laberinto |
| 8. Algoritmos 2 | Tablas hash por dentro · Backtracking · Programación dinámica 1 · Programación dinámica 2 · Grafos · Algoritmos voraces | Simulacro de entrevista |

### Fase 3: TypeScript (semanas 9 a 12)

| Semana | Días 1 a 6, un tema por día | Día 7 |
|---|---|---|
| 9. Bases con tipos | Variables y tipos · Funciones flecha · Arreglos y objetos · Interfaces y uniones · Async/await · Módulos y npm | Gestor de gastos en TypeScript |
| 10. Web | HTML y CSS · DOM · Eventos · Formularios · Fetch · Manejo de estado | Gestor de gastos en el navegador |
| 11. Servidor y datos | Consultas SQL · Joins · Diseño de tablas · Servidor HTTP · API REST · Validación | API de gastos con base de datos |
| 12. Proyecto final | Plan · Base de datos · API · Interfaz · Pruebas · Publicación | Presentar tu proyecto |

El gestor de gastos se repite a propósito. Lo haces en los tres lenguajes, así
comparas cómo resuelve cada uno el mismo problema, y al final tienes una
aplicación web completa para mostrar.

## Qué hay en la carpeta

```
Daily_code/
├── README.md
├── BITACORA.md            una línea por día
├── revisar.py             revisa tus ejercicios
└── semana_01_python/
    ├── dia_01_texto.py    aquí escribes tú
    ├── ...
    ├── pruebas.py         lo que usa revisar.py
    └── soluciones/        para el final de cada día
```

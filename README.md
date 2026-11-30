# Planificación multiobjetivo de drones
Python 3.10+; sin dependencias para ejecutar los experimentos. `make run` genera cuatro instancias y ejecuta 60 pruebas. `python run.py dataset/n10.json` acepta una instancia existente. Resultados: CSV por réplica y JSON con rutas (orden de entregas), objetivos y referencia de hipervolumen.

El modelo usa polígonos rectangulares alineados con los ejes, distancia euclídea, consumo unitario por distancia y riesgo sintético. Las entregas se realizan en el orden de la permutación; atravesar un punto no constituye entrega. La batería se recarga completamente en estaciones mediante una regla voraz. El cierre de caminos usa Floyd-Warshall; no explora todos los caminos físicos alternativos. BB explora órdenes con poda por dominancia y un presupuesto de 1500 nodos; `complete=False` indica que no hay certificado de optimalidad. Para explorar sin límite, llamar a `solve(n,ctx,seed,budget=float('inf'))` (puede ser extremadamente lento). La exactitud se restringe al modelo de evaluación fijo, no al problema físico general.

Las mediciones excluyen la preparación común del grafo y usan tracemalloc (memoria Python, no RSS). Las semillas son 0–4. Las métricas se normalizan por una referencia común por instancia. El informe acompaña este proyecto. Para publicar, crear un repositorio propio y subir estos archivos.
# actividad-2-drones

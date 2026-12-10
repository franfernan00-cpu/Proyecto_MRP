# Proyecto MRP (MILP)

Modelo de planificación de requerimientos de materiales y liberación de órdenes para el **ensamble de una silla** (`SILLA-01`), con **6 SKUs**, horizonte de **8 semanas** y lotes mínimos, resuelto con HiGHS mediante `scipy.optimize.milp`.

## Ejecutar en Colab
- [Abrir `Modelo_lineal_MRP_Ensamble_de_Silla.ipynb` en Google Colab](https://colab.research.google.com/github/franfernan00-cpu/Proyecto_MRP/blob/main/Modelo_lineal_MRP_Ensamble_de_Silla.ipynb)

## Contenido
- `Modelo_lineal_MRP_Ensamble_de_Silla.ipynb`: parámetros, formulación MILP, plan de liberaciones (`Z = 1860`) y tablas MRP por SKU.
- `Resultados_MRP_Silla.xlsx`: salida exportada con las hojas `Resumen`, `Liberaciones` y `SILLA-01` a `TABL-01`.


## Qué se ve en cada bloque del notebook

1. **Bloque 1 — Librerías:** importa `numpy`, `pandas` y `scipy.optimize` (`milp`, `LinearConstraint`, `Bounds`). Confirma que el entorno está listo (`Herramientas cargadas correctamente.`).
2. **Bloque 2 — Datos del caso:** define los 6 SKUs, *lead times* (`LT`), lotes mínimos (`LS`), inventario inicial (`I0`), cota `M = 1000.0`, demanda externa de `SILLA-01` y matriz BOM (`R[hijo, padre]`).
3. **Bloque 3 — Formulación MILP:** crea las variables enteras `x` (unidades liberadas) y binarias `delta` (activación de lote), la función objetivo con peso `8 - periodo` y las **144 restricciones** (48 de balance acumulado, 48 de lote mínimo y 48 de enlace con `M`).
4. **Bloque 4 — Solución y plan maestro:** ejecuta HiGHS, imprime el estado del solver, el óptimo **`Z = 1860`** y la tabla `PLAN DE LIBERACIONES DE PRODUCCIÓN` (qué SKU liberar y en qué semana).
5. **Bloque 5 — Tablas MRP por SKU:** reconstruye semana a semana requerimiento bruto, liberación, recepciones planeadas (desfasadas por `LT`) e inventario final para validar que no haya saldos negativos.
6. **Bloque 6 — Exportación a Excel:** genera `Resultados_MRP_Silla.xlsx` (hojas `Resumen`, `Liberaciones` y `SILLA-01` a `TABL-01`) y dispara la descarga en Colab.

## Parámetros base

| SKU | Descripción | LT (sem) | Lote mín. (`LS`) | Inv. inicial (`I0`) |
| :--- | :--- | :---: | :---: | :---: |
| `SILLA-01` | Silla terminada | 1 | 20 | 25 |
| `RESP-01` | Respaldo armado | 1 | 20 | 20 |
| `ASIE-01` | Asiento armado | 1 | 20 | 20 |
| `PATA-01` | Pata de madera | 1 | 100 | 100 |
| `LIST-01` | Listón de madera | 2 | 100 | 100 |
| `TABL-01` | Tablero acolchado | 1 | 30 | 30 |

- **BOM:** `1 RESP-01`, `1 ASIE-01` y `4 PATA-01` por `SILLA-01`; `4 LIST-01` por `RESP-01`; `1 TABL-01` por `ASIE-01`.
- **Demanda externa (`SILLA-01`):** `[5, 10, 10, 15, 10, 15, 10, 10]`.

# Proyecto MRP (MILP)

Modelo de planificación de requerimientos de materiales y liberación de órdenes para el **ensamble de una silla** (`SILLA-01`), con **6 SKUs**, horizonte de **8 semanas** y lotes mínimos, resuelto con HiGHS mediante `scipy.optimize.milp`.

## Ejecutar en Colab
- [Abrir `Modelo_lineal_MRP_Ensamble_de_Silla.ipynb` en Google Colab](https://colab.research.google.com/github/franfernan00-cpu/Proyecto_MRP/blob/main/Modelo_lineal_MRP_Ensamble_de_Silla.ipynb)


## Contenido
- `Modelo_lineal_MRP_Ensamble_de_Silla.ipynb`: parámetros, formulación MILP, plan de liberaciones (`Z = 1860`) y tablas MRP por SKU.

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

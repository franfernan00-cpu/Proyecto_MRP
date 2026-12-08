# Proyecto MRP (MILP)

Planificación de requerimientos de materiales para empaque de camarón congelado (6 SKU, 3 niveles, 10 días), resuelta con HiGHS vía `scipy.optimize.milp`.

## Archivos

- `datos.json`: horizonte, cota `M`, parámetros por SKU (`A`–`F`) y lista de materiales (BOM).
- `mrp.py`: formulación MILP, validación de saldos y lotes, y comparación sin lotes mínimos.
- `resultados.csv`: salida generada por `mrp.py`.

## Requisitos

```bash
pip install numpy scipy
```

## Ejecución

Coloca `mrp.py` y `datos.json` en la misma carpeta, abre una terminal ahí y ejecuta:

```bash
python mrp.py
```

## Salida esperada

- Consola: estado óptimo, `z = 108230.0`, `gap = 0.0` y escenario base sin lotes mínimos (`z = 73430.0`).
- Archivo generado: `resultados.csv` (requerimiento bruto, liberación, recepción e inventario final por SKU).

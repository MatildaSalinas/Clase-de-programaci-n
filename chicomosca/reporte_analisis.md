# Reporte del análisis de crecimiento vegetal

## Objetivo

Evaluar cómo el suelo donante y las enmiendas orgánicas derivadas de mosca soldado negra (MSN) se relacionan con el desempeño vegetal, con interés en maíz y agave, y estudiar la calidad del suelo asociado a los tratamientos.

## Datos y preparación

El análisis partió de `Experimentos_Maiz_Agave.xlsx`. Sus hojas se exportaron localmente a CSV. Esta copia pública incluye los seis archivos de datos experimentales:

- `csv/Meta.csv`
- `csv/01_Tratamientos.csv`
- `csv/02_Suelos.csv`
- `csv/03_Maiz_Growth.csv`
- `csv/04_Maiz_Development_SPAD.csv`
- `csv/05_Maiz_Harvest.csv`

Se excluyeron el libro Excel original y `Agroecología.csv` de la publicación porque contienen información personal de estudiantes en la hoja de participantes.

Las alturas se tomaron de `03_Maiz_Growth.csv`, en las columnas M1–M5. Las filas de crecimiento se asociaron con sus tratamientos mediante charola, renglón y columna. La tabla contiene 504 registros de crecimiento; se encontraron alturas para 438 plantas en M1, 463 en M2, 461 en M3, 463 en M4 y 463 en M5. M6 aún no tiene alturas registradas.

El archivo de tratamientos incluye maíz y agave, pero las hojas de crecimiento disponibles contienen mediciones de maíz. Por eso las gráficas de altura corresponden solo a maíz; aún no se generaron comparaciones de altura para agave.

## Gráficas

### Crecimiento por tipo y dosis de frass MSN

[Ver la gráfica de crecimiento por enmienda MSN](graficas_crecimiento_enmienda_msn.png)

La imagen contiene tres paneles: frass húmedo, seco y autoclavado. En cada panel se comparan las alturas medias en M1–M5 para las concentraciones de frass disponibles. El control sin frass aparece como referencia. Las medias agrupan las concentraciones de suelo donante, por lo que esta visualización es descriptiva y no separa el efecto del frass del efecto del suelo donante. Las barras muestran el error estándar.

### Crecimiento por concentración de suelo donante

[Ver la gráfica de crecimiento por suelo donante](graficas_crecimiento_suelo_donante.png)

La versión actual está organizada en seis paneles, uno por concentración de suelo donante. Dentro de cada panel se comparan las curvas de control, frass húmedo, seco y autoclavado a través de M1–M5. En cada tipo de frass, los promedios agrupan las concentraciones de frass disponibles (1–20%). El panel de 100% incluye solo el control sin frass, ya que no hay otros tipos de enmienda registrados para esa proporción. Las barras muestran el error estándar.

También se generaron versiones anteriores de las gráficas, que permanecen en la carpeta del proyecto.

## Dependencias de Python

El entorno activo cuenta con `pandas`, `numpy`, `scipy` y `matplotlib`. También se instaló `openpyxl`, necesario para leer archivos Excel con pandas.

## Alcance y próximos pasos

Las figuras resumen patrones observados; por sí solas no demuestran que un tratamiento cause cambios en el crecimiento. Para estimar efectos con mayor rigor, el análisis debe considerar el diseño experimental, la replicación, la variación entre mediciones y la interacción entre la concentración de suelo donante y la dosis/tipo de frass. También falta incorporar las mediciones de suelo y datos de crecimiento de agave para responder el objetivo completo del proyecto.

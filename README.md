# Dashboard macroeconómico del Perú
Tablero interactivo (HTML) de PBI real e inflación del Perú 2021–2025, con CSV y medidas DAX para Power BI. Prototipo; el PBIX nativo está pendiente.

## Objetivo
Presentar de forma clara el crecimiento del PBI real y la inflación de fin de periodo del Perú en 2021–2025, y dejar preparadas las medidas DAX para replicar el tablero en Power BI.

## Datos
Históricos 2021–2025 del FMI, [Consulta del Artículo IV 2026, marco macroeconómico de mediano plazo](https://www.elibrary.imf.org/view/journals/002/2026/113/article-A001-en.xml). PBI real: variación anual; inflación: fin de periodo. Sin proyecciones. **Pendiente: contrastar las cifras de `macro.csv` con la publicación del FMI** (no pude acceder a la página en la verificación del 8/12/2026).

| Año | PBI real (%) | Inflación fin de periodo (%) |
|---|---|---|
| 2021 | 13.4 | 6.4 |
| 2022 | 2.8 | 8.5 |
| 2023 | −0.4 | 3.2 |
| 2024 | 3.5 | 2.0 |
| 2025 | 3.4 | 1.5 |

## Herramientas
Python, pandas, Plotly (HTML interactivo; carga Plotly desde CDN), medidas DAX (`medidas_dax.txt`) para Power BI.

## Uso
```bash
pip install -r requirements.txt
python analisis.py     # regenera dashboard.html
```
Abra `dashboard.html` en el navegador (requiere conexión a internet para cargar Plotly). Para Power BI, importe `macro.csv` como tabla `Macro` y use las medidas DAX. **No se incluye un PBIX nativo (pendiente)**. Los datos son una instantánea y pueden revisarse.

![Resumen](macro_thumb.png)

## Autoría y estado de validación
Ejercicio de aprendizaje preparado con asistencia de IA y publicado con fines académicos y de portafolio. Los resultados de este repositorio se reprodujeron ejecutando el código incluido (8 de diciembre de 2026); la revisión y réplica personal de la autora continúa. No constituye asesoramiento financiero, modelo de decisión crediticia ni publicación científica.

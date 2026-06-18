# Human Development Analysis

Análisis exploratorio del Índice de Desarrollo Humano (HDI) a nivel global,
usando datos del PNUD para 195 países entre 1990 y 2021.

## Objetivo
Identificar patrones de desarrollo humano a lo largo del tiempo:
qué regiones mejoraron más, qué países retrocedieron, y cómo se
distribuye la brecha entre grupos de desarrollo.

## Dataset
- Fuente: [UNDP Human Development Index Dataset](https://www.kaggle.com/datasets/iamsouravbanerjee/human-development-index-dataset)
- 195 países, 32 años de datos (1990–2021)
- Indicadores: HDI, esperanza de vida, años de escolaridad, ingreso per cápita

## Estructura del proyecto

HDI-Education-Analysis/

├── data/          # CSV crudo (no versionado)

├── notebooks/     # Scripts de análisis por etapa

├── output/        # CSVs procesados (no versionados)

└── README.md

## Pipeline
| Script | Descripción |
|---|---|
| `00_descarga.py` | Descarga el dataset desde Kaggle |
| `01_exploracion.py` | Inspección inicial del dataset crudo |
| `02_limpieza.py` | Transformación wide→long, renombrado, exportación |
| `03_analisis.py` | Análisis por región, grupo de desarrollo y evolución histórica |

## Hallazgos principales
- **EAP domina la mejora absoluta:** China, Vietnam, Cambodia y Tailandia
  están entre los 10 países con mayor crecimiento de HDI en 30 años
- **La brecha no se cierra:** entre grupos Very High y Low se redujo
  solo 0.016 puntos en tres décadas
- **SSA concentra el rezago:** 46 países con HDI promedio de 0.544 en 2021

## Stack
Python · Pandas · VS Code
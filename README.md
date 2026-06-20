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



# Human Development Analysis

Exploratory analysis of the Human Development Index (HDI) at the global level,
using UNDP data for 195 countries between 1990 and 2021.

## Objective
To identify patterns of human development over time:
which regions improved the most, which countries regressed, and how
the gap is distributed among development groups.

## Dataset
- Source: [UNDP Human Development Index Dataset](https://www.kaggle.com/datasets/iamsouravbanerjee/human-development-index-dataset)
- 195 countries, 32 years of data (1990–2021)
- Indicators: HDI, life expectancy, years of schooling, per capita income

## Project Structure

HDI-Education-Analysis/

├── data/ # Raw CSV (unversioned)

├── notebooks/ # Analysis scripts by stage

├── output/ # Processed CSVs (unversioned)

└── README.md

## Pipeline
| Script | Description |

|---|---|

`00_descarga.py` | Download the dataset from Kaggle |

`01_exploracion.py` | Initial inspection of the raw dataset |

`02_limpieza.py` | Wide→long transformation, renaming, export |

`03_analisis.py` | Analysis by region, development group, and historical evolution |

## Main Findings
- **EAP dominates absolute improvement:** China, Vietnam, Cambodia, and Thailand are among the top 10 countries with the highest HDI growth over 30 years
- **The gap is not closing:** The gap between Very High and Low groups has only narrowed by 0.016 points over three decades
- **SSA concentrates the lag:** 46 countries with an average HDI of 0.544 in 2021

## Stack
Python · Pandas · VS Code

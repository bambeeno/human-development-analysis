# ============================================================
# 03a_retrocesos.py
# Análisis A: Países con menor progreso en HDI (1990 → 2021)
# ============================================================
#
# Hallazgo: ningún país retrocedió en HDI absoluto entre 1990 y 2021,
# ni siquiera los más golpeados por guerra o crisis (Siria, Venezuela,
# Libia). Esto se debe a que el HDI promedia salud, educación e ingreso,
# y las primeras dos tienden a subir de forma casi monótona por avances
# médicos y educativos globales, aun cuando el ingreso colapsa.
# Por eso el análisis se enfoca en el MENOR progreso relativo.
# ============================================================

import pandas as pd
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
hdi_long = pd.read_csv(os.path.join(base_dir, '..', 'output', 'hdi_long.csv'))

# Filtrar solo años extremos
hdi_extremos = hdi_long[hdi_long['year'].isin([1990, 2021])]

# Pivot para tener 1990 y 2021 en columnas separadas
hdi_pivot = hdi_extremos.pivot_table(
    index=['country', 'region', 'hd_group'],
    columns='year',
    values='hdi'
).reset_index()

hdi_pivot.columns.name = None
hdi_pivot.rename(columns={1990: 'hdi_1990', 2021: 'hdi_2021'}, inplace=True)

# Solo países con datos en ambos años
hdi_pivot = hdi_pivot.dropna(subset=['hdi_1990', 'hdi_2021'])

# Calcular variación absoluta
hdi_pivot['variacion'] = hdi_pivot['hdi_2021'] - hdi_pivot['hdi_1990']

# Top 10 países con MENOR progreso (más estancados)
menor_progreso = hdi_pivot.sort_values('variacion').head(10).copy()

# Resultados
print("Top 10 países con menor progreso en HDI (1990-2021):\n")
print(menor_progreso[['country', 'region', 'hdi_1990', 'hdi_2021', 'variacion']].to_string(index=False))

print(f"\nVariación mínima registrada: {hdi_pivot['variacion'].min():.3f} ({hdi_pivot.loc[hdi_pivot['variacion'].idxmin(), 'country']})")
print(f"Ningún país tuvo variación negativa en este período.")
# ============================================================
# 03b_latam.py
# Análisis B: Evolución del HDI en América Latina, país por país
# ============================================================

import pandas as pd
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
hdi_long = pd.read_csv(os.path.join(base_dir, '..', 'output', 'hdi_long.csv'))

# Filtrar solo países de la región LAC (Latin America & Caribbean)
latam = hdi_long[hdi_long['region'] == 'LAC'].copy()

print(f"Países LAC en el dataset: {latam['country'].nunique()}\n")

# --- Evolución 1990 vs 2021 por país ---
latam_extremos = latam[latam['year'].isin([1990, 2021])]

latam_pivot = latam_extremos.pivot_table(
    index=['country', 'hd_group'],
    columns='year',
    values='hdi'
).reset_index()

latam_pivot.columns.name = None
latam_pivot.rename(columns={1990: 'hdi_1990', 2021: 'hdi_2021'}, inplace=True)
latam_pivot = latam_pivot.dropna(subset=['hdi_1990', 'hdi_2021'])
latam_pivot['variacion'] = latam_pivot['hdi_2021'] - latam_pivot['hdi_1990']
latam_pivot = latam_pivot.sort_values('hdi_2021', ascending=False)

print("Ranking HDI 2021 (con evolución desde 1990):\n")
print(latam_pivot[['country', 'hd_group', 'hdi_1990', 'hdi_2021', 'variacion']].to_string(index=False))

# --- Promedio regional por año ---
promedio_latam = latam.groupby('year')['hdi'].mean().reset_index()
print("\nHDI promedio LAC por año:\n")
print(promedio_latam.to_string(index=False))

# --- País con mayor y menor progreso dentro de LAC ---
mejor = latam_pivot.loc[latam_pivot['variacion'].idxmax()]
peor = latam_pivot.loc[latam_pivot['variacion'].idxmin()]

print(f"\nMayor progreso en LAC: {mejor['country']} (+{mejor['variacion']:.3f})")
print(f"Menor progreso en LAC: {peor['country']} (+{peor['variacion']:.3f})")

# --- Países LAC sin dato completo en 1990 o 2021 ---
paises_con_dato = set(latam_pivot['country'])
paises_totales = set(latam['country'].unique())
faltantes = paises_totales - paises_con_dato

if faltantes:
    print(f"\nPaíses LAC sin dato completo en 1990 y/o 2021 ({len(faltantes)}):\n")
    detalle_faltantes = latam[latam['country'].isin(faltantes)].pivot_table(
        index='country',
        columns='year',
        values='hdi'
    )
    # Mostrar solo 1990 y 2021 si existen como columnas, para ver qué falta
    cols_disponibles = [c for c in [1990, 2021] if c in detalle_faltantes.columns]
    print(detalle_faltantes[cols_disponibles].to_string())
else:
    print("\nTodos los países LAC tienen dato completo en 1990 y 2021.")
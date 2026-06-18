import pandas as pd
import os

# ==== CARGA DATASET ===
path_data = r"C:\Users\lucia\OneDrive\Desktop\ALE 01\Proyectos\Data Engineer Projects\HDI-Education-Analysis\data"
df = pd.read_csv(os.path.join(path_data, "hdi_full.csv"))

# === PASO 1: Quedarse solo con columnas relevantes ===
# Columnas base (identificadores)
cols_base = ['ISO3', 'Country', 'Human Development Groups', 'UNDP Developing Regions','HDI Rank (2021)']

#Filtrar solo columnas de HDI por año
# En vez de escribirlas a mano, usamos list comprehension para quedarnos solo con las columnas que contienen "HDI" y el año entre paréntesis
# Equivalente SQL: WHERE column_name LIKE 'HUman Development Index%'
cols_hdi = [c for c in df.columns if c.startswith('Human Development Index (')]

df_hdi = df[cols_base + cols_hdi].copy()

print("Columnas totales originales:", df.shape[1])
print("Columnas después de filtrar:", df_hdi.shape[1])
print("Países:", df_hdi.shape[0])


# WIDE -> LONG
# id_vars: columnas que NO se tocan(los identificadores)
# value_vars: columnas que se "derriten" (los años)
# var_name: cómo se llama la columna nueva con los nombres originales
# value_name: cómo se llama la columna nueva con los valores
df_long = df_hdi.melt(
    id_vars=cols_base,
    value_vars=cols_hdi,
    var_name='indicador_raw',
    value_name='hdi'
)
# El año quedó como string tipo 'Human Development Index (1990)'
# Extraemos solo el número con regex - equivalente a un SUBSTRING en SQL
df_long['year'] = df_long['indicador_raw'].str.extract(r'\((\d{4})\)').astype(int)

# Ya no necesitamos la columna con el nombre largo
df_long = df_long.drop(columns='indicador_raw')

print("Shape después del melt:", df_long.shape)
print("\nPrimeras filas:")
print(df_long.head(10).to_string())

# RENOMBRAR A SNAKE_CASE
df_long = df_long.rename(columns={
    'ISO3': 'iso3',
    'Country': 'country',
    'Human Development Groups': 'hd_group',
    'UNDP Developing Regions': 'region',
    'HDI Rank (2021)': 'hdi_rank_2021'
})

# RESUMEN DE NULOS
total = len(df_long)
nulos_hdi = df_long['hdi'].isnull().sum()
print(f"Filas totales: {total}")
print(f"Nulos en HDI: {nulos_hdi} ({nulos_hdi/total:.1%})")

# GUARDAR
path_output = r"C:\Users\lucia\OneDrive\Desktop\ALE 01\Proyectos\Data Engineer Projects\HDI-Education-Analysis\output"
df_long.to_csv(os.path.join(path_output, "hdi_long.csv"), index=False)
print("\n Guardado en output/hdi_long.csv")
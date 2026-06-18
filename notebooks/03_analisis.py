import pandas as pd
import os

# Cargamos el CSV ya limpio - nunca el original
path_output = r"C:\Users\lucia\OneDrive\Desktop\ALE 01\Proyectos\Data Engineer Projects\HDI-Education-Analysis\output"
df = pd.read_csv(os.path.join(path_output, "hdi_long.csv"))

# Filtramos solo 1990 y 2021, descartando nulos
# Equivalente SQL: WHERE year IN (1990, 2021) AND hdi IS NOT NULL
df_edges = df[df['year'].isin([1990, 2021])].dropna(subset=['hdi'])

# Pivot: una fila por país, columnas 1990 y 2021
# Esto es el inverso del melt - lo hacemos solo para esta comparación puntual
df_pivot = df_edges.pivot(index=['iso3', 'country', 'hd_group', 'region'],
                            columns='year',
                            values='hdi').reset_index()

df_pivot.columns.name = None
df_pivot = df_pivot.rename(columns={1990: 'hdi_1990', 2021: 'hdi_2021'})

# Calcular mejora absoluta
df_pivot['mejora'] = (df_pivot['hdi_2021'] - df_pivot['hdi_1990']).round(3)

# Top 10 países que más mejoraron
top10 = df_pivot.sort_values('mejora', ascending=False).head(10)
print("=== TOP 10 PAISES CON MAYOR MEJORA EN HDI (1990-2021) ===")
print(top10[['country', 'hd_group', 'region', 'hdi_1990', 'hdi_2021', 'mejora']].to_string(index=False))

# PROMEDIO HDI POR REGION EN 2021
# Equivalente SQL:
# SELECT region, AVG(hdi), COUNT(*) FROM df
# WHERE year = 2021 AND hdi IS NOT NULL
# GROUP BY region ORDER BY AVG(hdi) DESC

df_2021 = df[(df['year'] == 2021) & (df['hdi'].notna())]

region_summary = df_2021.groupby('region').agg(
    hdi_promedio=('hdi', 'mean'),
    cantidad_paises=('country', 'count')
).round(3).sort_values('hdi_promedio', ascending=False).reset_index()

print("\n=== HDI PROMEDIO POR REGION (2021) ===")
print(region_summary.to_string(index=False))

# EVOLUCION HISTORICA POR GRUPO DE DESARROLLO
# Equivalente SQL:
# SELECT hd_group, year, AVG(hdi) FROM df
# WHERE hdi IS NOT NULL
# GROUP BY hd_group, year ORDER BY year

evolucion = df[df['hdi'].notna()].groupby(['hd_group', 'year']).agg(
    hdi_promedio=('hdi', 'mean')
).round(3).reset_index()

# Ver solo años clave para no inundar la pantalla
años_clave = [1990, 1995, 2000, 2005, 2010, 2015, 2021]
evolucion_filtrada = evolucion[evolucion['year'].isin(años_clave)]

# Pivot para leer más fácil - una columna por grupo
tabla = evolucion_filtrada.pivot(index='year', columns='hd_group', values='hdi_promedio')
tabla.columns.name = None

print("\n=== EVOLUCION HDI PROMEDIO POR GRUPO DE DESARROLLO ===")
print(tabla.to_string())


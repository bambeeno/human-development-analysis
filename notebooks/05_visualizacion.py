# ============================================================
# 05_visualizacion.py
# Generar 5 gráficos clave del análisis HDI, con paleta personalizada
# Fondo transparente para integrar en Canva
# ============================================================

import pandas as pd
import os
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# ------------------------------------------------------------
# Paleta de colores
# ------------------------------------------------------------
NARANJA = '#FF9408'
TERRACOTA = '#CA3F16'
VINO = '#E0395A'  # más claro que #95122C, para mejor contraste sobre fondo oscuro
NEGRO = '#100C08'
CREMA = '#FFFDD0'
DURAZNO = '#FFE7D0'
TEXTO_CLARO = '#F3F0E4'  # texto principal sobre fondo oscuro
GRIS_GRILLA = '#4A4640'  # grilla sutil sobre fondo oscuro

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['text.color'] = TEXTO_CLARO
plt.rcParams['axes.edgecolor'] = TEXTO_CLARO
plt.rcParams['axes.labelcolor'] = TEXTO_CLARO
plt.rcParams['xtick.color'] = TEXTO_CLARO
plt.rcParams['ytick.color'] = TEXTO_CLARO


base_dir = os.path.dirname(os.path.abspath(__file__))
hdi_long = pd.read_csv(os.path.join(base_dir, '..', 'output', 'hdi_long.csv'))

OUT_DIR = os.path.join(base_dir, '..', 'output', 'graficos')
os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# GRÁFICO 1: Evolución del HDI promedio por región (1990-2021)
# ============================================================
regiones = hdi_long.groupby(['region', 'year'])['hdi'].mean().reset_index()
regiones = regiones.dropna(subset=['region'])

nombres_region = {
    'SSA': 'África Subsahariana',
    'AS': 'Estados Árabes',
    'EAP': 'Asia Oriental y Pacífico',
    'ECA': 'Europa y Asia Central',
    'LAC': 'América Latina y Caribe',
    'SA': 'Asia del Sur',
}
colores_region = {
    'SSA': VINO,
    'AS': TERRACOTA,
    'EAP': NARANJA,
    'ECA': '#D9A441',
    'LAC': '#7A1B2E',
    'SA': '#E0622D',
}

fig, ax = plt.subplots(figsize=(10, 6), facecolor='none')
ax.set_facecolor('none')

for region_code, grupo in regiones.groupby('region'):
    grupo = grupo.sort_values('year')
    ax.plot(grupo['year'], grupo['hdi'],
            label=nombres_region.get(region_code, region_code),
            color=colores_region.get(region_code, NEGRO),
            linewidth=2.5)

ax.set_title('Evolución del HDI promedio por región (1990–2021)', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('Año', fontsize=11)
ax.set_ylabel('HDI promedio', fontsize=11)
ax.grid(True, color=GRIS_GRILLA, linewidth=0.7, alpha=0.6)
ax.spines[['top', 'right']].set_visible(False)
ax.legend(frameon=False, fontsize=9, loc='lower right')
plt.tight_layout()
plt.savefig(f'{OUT_DIR}/01_evolucion_regiones.png', dpi=200, transparent=True)
plt.close()

# ============================================================
# GRÁFICO 2: Top 10 menor progreso global (1990-2021)
# ============================================================
extremos = hdi_long[hdi_long['year'].isin([1990, 2021])]
pivot_global = extremos.pivot_table(
    index=['country', 'region'], columns='year', values='hdi'
).reset_index()
pivot_global.columns.name = None
pivot_global.rename(columns={1990: 'hdi_1990', 2021: 'hdi_2021'}, inplace=True)
pivot_global = pivot_global.dropna(subset=['hdi_1990', 'hdi_2021'])
pivot_global['variacion'] = pivot_global['hdi_2021'] - pivot_global['hdi_1990']
menor_progreso = pivot_global.sort_values('variacion').head(10).sort_values('variacion', ascending=False)

fig, ax = plt.subplots(figsize=(10, 6), facecolor='none')
ax.set_facecolor('none')

bars = ax.barh(menor_progreso['country'], menor_progreso['variacion'], color=TERRACOTA, height=0.6)
bars[-1].set_color(VINO)  # destacar el más bajo (Siria)

for bar, val in zip(bars, menor_progreso['variacion']):
    ax.text(val + 0.002, bar.get_y() + bar.get_height()/2, f'+{val:.3f}',
            va='center', fontsize=9, color=TEXTO_CLARO)

ax.set_title('Top 10 países con menor progreso en HDI (1990–2021)', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('Variación absoluta de HDI', fontsize=11)
ax.grid(True, axis='x', color=GRIS_GRILLA, linewidth=0.7, alpha=0.6)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig(f'{OUT_DIR}/02_menor_progreso_global.png', dpi=200, transparent=True)
plt.close()

# ============================================================
# GRÁFICO 3: Ranking LATAM 2021 con variación desde 1990
# ============================================================
latam = hdi_long[hdi_long['region'] == 'LAC'].copy()
latam_extremos = latam[latam['year'].isin([1990, 2021])]
latam_pivot = latam_extremos.pivot_table(
    index='country', columns='year', values='hdi'
).reset_index()
latam_pivot.columns.name = None
latam_pivot.rename(columns={1990: 'hdi_1990', 2021: 'hdi_2021'}, inplace=True)
latam_pivot = latam_pivot.dropna(subset=['hdi_1990', 'hdi_2021'])
latam_pivot['variacion'] = latam_pivot['hdi_2021'] - latam_pivot['hdi_1990']
latam_pivot = latam_pivot.sort_values('hdi_2021', ascending=True)

fig, ax = plt.subplots(figsize=(10, 9), facecolor='none')
ax.set_facecolor('none')

ax.barh(latam_pivot['country'], latam_pivot['hdi_2021'], color=NARANJA, height=0.6, label='HDI 2021')
ax.barh(latam_pivot['country'], latam_pivot['hdi_1990'], color='#9C9890', height=0.25, alpha=0.75, label='HDI 1990')

ax.set_title('Ranking de HDI en América Latina y el Caribe (2021 vs. 1990)', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('HDI', fontsize=11)
ax.grid(True, axis='x', color=GRIS_GRILLA, linewidth=0.7, alpha=0.6)
ax.spines[['top', 'right']].set_visible(False)
ax.legend(frameon=False, fontsize=9, loc='lower right')
plt.tight_layout()
plt.savefig(f'{OUT_DIR}/03_ranking_latam.png', dpi=200, transparent=True)
plt.close()

# ============================================================
# GRÁFICO 4: Caída pandémica 2019-2021 en LATAM
# ============================================================
promedio_latam = latam.groupby('year')['hdi'].mean().reset_index()
zoom = promedio_latam[(promedio_latam['year'] >= 2010) & (promedio_latam['year'] <= 2021)]

fig, ax = plt.subplots(figsize=(10, 6), facecolor='none')
ax.set_facecolor('none')

ax.plot(zoom['year'], zoom['hdi'], color='#9C9890', linewidth=2.5, marker='o', markersize=5)

# Resaltar el tramo de caída
caida = zoom[zoom['year'] >= 2019]
ax.plot(caida['year'], caida['hdi'], color=VINO, linewidth=3.5, marker='o', markersize=7, zorder=5)

ax.annotate('Caída pandémica\n(única en 31 años de serie)',
            xy=(2020.5, caida['hdi'].min()),
            xytext=(2014, caida['hdi'].min() - 0.005),
            fontsize=10, color=VINO, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=VINO, lw=1.5))

ax.set_title('HDI promedio en LATAM: la caída pandémica (2019–2021)', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('Año', fontsize=11)
ax.set_ylabel('HDI promedio', fontsize=11)
ax.grid(True, color=GRIS_GRILLA, linewidth=0.7, alpha=0.6)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig(f'{OUT_DIR}/04_caida_pandemia.png', dpi=200, transparent=True)
plt.close()

# ============================================================
# GRÁFICO 5: Cobertura PNUD - países sin dato por año (1990-2021)
# ============================================================
nulos_por_año = hdi_long[hdi_long['hdi'].isna()].groupby('year').size().reset_index(name='paises_sin_dato')

fig, ax = plt.subplots(figsize=(10, 6), facecolor='none')
ax.set_facecolor('none')

ax.fill_between(nulos_por_año['year'], nulos_por_año['paises_sin_dato'], color=NARANJA, alpha=0.35)
ax.plot(nulos_por_año['year'], nulos_por_año['paises_sin_dato'], color=VINO, linewidth=2.5, marker='o', markersize=4)

ax.annotate('1990: 54 países sin dato\n(microestados, países aún no\nindependizados, regímenes\nque no reportan)',
            xy=(1990, 54), xytext=(1996, 48),
            fontsize=9, color=TEXTO_CLARO,
            arrowprops=dict(arrowstyle='->', color=TEXTO_CLARO, lw=1.2))

ax.annotate('2021: solo 4 países\nsin dato', xy=(2021, 4), xytext=(2008, 15),
            fontsize=9, color=TEXTO_CLARO,
            arrowprops=dict(arrowstyle='->', color=TEXTO_CLARO, lw=1.2))

ax.set_title('Expansión de la cobertura del PNUD (1990–2021)', fontsize=15, fontweight='bold', pad=15)
ax.set_xlabel('Año', fontsize=11)
ax.set_ylabel('Países sin dato de HDI', fontsize=11)
ax.grid(True, color=GRIS_GRILLA, linewidth=0.7, alpha=0.6)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout()
plt.savefig(f'{OUT_DIR}/05_cobertura_pnud.png', dpi=200, transparent=True)
plt.close()

print("5 gráficos generados en", OUT_DIR)
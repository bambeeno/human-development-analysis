# ============================================================
# 04_exportar.py
# Consolidar resultados en un Excel profesional con varias hojas
# ============================================================

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

base_dir = os.path.dirname(os.path.abspath(__file__))
output_dir = os.path.join(base_dir, '..', 'output')

hdi_long = pd.read_csv(os.path.join(output_dir, 'hdi_long.csv'))


# ------------------------------------------------------------
# Recalcular los datasets de los análisis A y B
# ------------------------------------------------------------

# --- Análisis A: menor progreso global ---
extremos = hdi_long[hdi_long['year'].isin([1990, 2021])]
pivot_global = extremos.pivot_table(
    index=['country', 'region', 'hd_group'], columns='year', values='hdi'
).reset_index()
pivot_global.columns.name = None
pivot_global.rename(columns={1990: 'hdi_1990', 2021: 'hdi_2021'}, inplace=True)
pivot_global = pivot_global.dropna(subset=['hdi_1990', 'hdi_2021'])
pivot_global['variacion'] = pivot_global['hdi_2021'] - pivot_global['hdi_1990']
menor_progreso = pivot_global.sort_values('variacion').head(10)[
    ['country', 'region', 'hdi_1990', 'hdi_2021', 'variacion']
]

# --- Análisis B: LATAM ---
latam = hdi_long[hdi_long['region'] == 'LAC'].copy()
latam_extremos = latam[latam['year'].isin([1990, 2021])]
latam_pivot = latam_extremos.pivot_table(
    index=['country', 'hd_group'], columns='year', values='hdi'
).reset_index()
latam_pivot.columns.name = None
latam_pivot.rename(columns={1990: 'hdi_1990', 2021: 'hdi_2021'}, inplace=True)
latam_pivot = latam_pivot.dropna(subset=['hdi_1990', 'hdi_2021'])
latam_pivot['variacion'] = latam_pivot['hdi_2021'] - latam_pivot['hdi_1990']
latam_pivot = latam_pivot.sort_values('hdi_2021', ascending=False)[
    ['country', 'hd_group', 'hdi_1990', 'hdi_2021', 'variacion']
]

paises_con_dato = set(latam_pivot['country'])
faltantes = set(latam['country'].unique()) - paises_con_dato
latam_faltantes = latam[latam['country'].isin(faltantes)].pivot_table(
    index='country', columns='year', values='hdi'
).reset_index()

# ------------------------------------------------------------
# Resumen ejecutivo (texto)
# ------------------------------------------------------------
resumen_rows = [
    ["Análisis de Desarrollo Humano (HDI) — 1990-2021", ""],
    ["", ""],
    ["Hallazgo 1", "Ningún país retrocedió en HDI absoluto entre 1990 y 2021, "
                    "ni siquiera Siria, Libia o Venezuela pese a guerra/crisis."],
    ["Hallazgo 2", "Siria tuvo el menor progreso global (+0.015), seguida por "
                    "Saint Lucia, Venezuela y Lesotho."],
    ["Hallazgo 3", "El HDI promedio de América Latina y el Caribe cayó dos años "
                    "consecutivos (2019→2020→2021), la única caída sostenida "
                    "desde 1990 — atribuible a la pandemia."],
    ["Hallazgo 4", "Guyana tuvo el mayor progreso en LATAM (+0.205), posiblemente "
                    "ligado al boom petrolero reciente."],
    ["Hallazgo 5", f"{len(faltantes)} países LATAM (microestados caribeños) no "
                    "tienen dato de 1990, solo de años más recientes."],
    ["Hallazgo 6", "Los vacíos de HDI en el dataset completo no son errores: "
                    "reflejan ausencia real de cobertura en la fuente (PNUD), "
                    "concentrada en 1990-1999 (picos de 54 países/año) y bajando "
                    "a casi cero hacia 2021. Causas: países que aún no existían "
                    "como soberanos (South Sudan, ex-Yugoslavia), microestados sin "
                    "capacidad estadística (Mónaco, Nauru, Liechtenstein), y "
                    "regímenes que no reportan datos (Corea del Norte)."],
]

# ------------------------------------------------------------
# Crear workbook
# ------------------------------------------------------------
wb = Workbook()
FONT_NAME = 'Arial'
header_font = Font(name=FONT_NAME, bold=True, color='FFFFFF')
header_fill = PatternFill('solid', start_color='2F5496')
title_font = Font(name=FONT_NAME, bold=True, size=14)
label_font = Font(name=FONT_NAME, bold=True)
body_font = Font(name=FONT_NAME)

def estilizar_hoja(ws, df, start_row=1):
    for col_idx, col_name in enumerate(df.columns, start=1):
        cell = ws.cell(row=start_row, column=col_idx, value=col_name)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center')
    for row_idx, row in enumerate(df.itertuples(index=False), start=start_row + 1):
        for col_idx, value in enumerate(row, start=1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.font = body_font
            if isinstance(value, float):
                cell.number_format = '0.000'
    for col_idx, col_name in enumerate(df.columns, start=1):
        max_len = max(df[col_name].apply(lambda x: len(str(x))).max(), len(str(col_name)))
        ws.column_dimensions[get_column_letter(col_idx)].width = max_len + 4

# --- Hoja Resumen ---
ws_resumen = wb.active
ws_resumen.title = 'Resumen'
ws_resumen['A1'] = resumen_rows[0][0]
ws_resumen['A1'].font = title_font
ws_resumen.merge_cells('A1:B1')

for i, (label, texto) in enumerate(resumen_rows[2:], start=3):
    ws_resumen.cell(row=i, column=1, value=label).font = label_font
    cell = ws_resumen.cell(row=i, column=2, value=texto)
    cell.font = body_font
    cell.alignment = Alignment(wrap_text=True, vertical='top')

ws_resumen.column_dimensions['A'].width = 14
ws_resumen.column_dimensions['B'].width = 90

# --- Hoja Menor Progreso Global ---
ws_a = wb.create_sheet('Menor_Progreso_Global')
estilizar_hoja(ws_a, menor_progreso)

# --- Hoja LATAM ---
ws_b = wb.create_sheet('LATAM')
estilizar_hoja(ws_b, latam_pivot)

# Agregar tabla de faltantes debajo, con separación
fila_inicio_faltantes = len(latam_pivot) + 4
ws_b.cell(row=fila_inicio_faltantes - 1, column=1,
            value='Países LATAM sin dato completo (1990 y/o 2021)').font = label_font
estilizar_hoja(ws_b, latam_faltantes, start_row=fila_inicio_faltantes)

# --- Hoja Dataset Completo ---
ws_full = wb.create_sheet('HDI_Long_Completo')
estilizar_hoja(ws_full, hdi_long)

# ------------------------------------------------------------
# Guardar
# ------------------------------------------------------------
output_path = os.path.join(output_dir, 'hdi_analisis_completo.xlsx')
wb.save(output_path)
print(f"Excel exportado: {output_path}")
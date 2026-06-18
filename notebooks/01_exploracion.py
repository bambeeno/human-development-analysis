import pandas as pd
import os

path = r"C:\Users\lucia\OneDrive\Desktop\ALE 01\Proyectos\Data Engineer Projects\HDI-Education-Analysis\data"
df = pd.read_csv(os.path.join(path, "hdi_full.csv"))

print("===  SHAPE ===")
print(df.shape)

print("\n=== COLUMNAS ===")
print(df.columns.tolist())

print("\n=== TIPOS ===")
print(df.dtypes)

print("\n=== PRIMERAS FILAS ===")
print(df.head(3).to_string())

print("\n=== NULOS ===")
print(df.isnull().sum())


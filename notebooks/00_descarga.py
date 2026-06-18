import kagglehub
import pandas as pd
import os

# Descargar dataset
path = kagglehub.dataset_download("iamsouravbanerjee/human-development-index-dataset")
print("Path:", path)

# Ver qué archivos bajaron
print(os.listdir(path))
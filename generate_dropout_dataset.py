# ==========================================
# Generador de Dataset Sintetico de Desercion Estudiantil
# ==========================================

import pandas as pd
import numpy as np

# Semilla para reproducibilidad
np.random.seed(42)

# Numero de estudiantes en el dataset
n = 500

# -------------------------------
# 1. Variables demograficas
# -------------------------------
edad = np.random.randint(16, 30, n)  # Edad entre 16 y 30 anos
genero = np.random.choice(['Masculino', 'Femenino', 'Otro'], n, p=[0.48, 0.48, 0.04])
origen = np.random.choice(['Urbano', 'Rural'], n, p=[0.7, 0.3])

# -------------------------------
# 2. Variables academicas
# -------------------------------
promedio_bachillerato = np.round(np.random.normal(3.5, 0.5, n), 2)   # Escala 0–5
examen_admision = np.round(np.random.normal(60, 15, n), 1)           # Escala 0–100
notas_primer_semestre = np.round(np.random.normal(3.2, 0.7, n), 2)   # Escala 0–5

# -------------------------------
# 3. Variables financieras
# -------------------------------
nivel_socioeconomico = np.random.choice(['Bajo', 'Medio', 'Alto'], n, p=[0.4, 0.4, 0.2])
beca = np.random.choice([0, 1], n, p=[0.7, 0.3])   # 1 = tiene beca, 0 = no tiene
prestamo = np.random.choice([0, 1], n, p=[0.6, 0.4])  # 1 = tiene prestamo, 0 = no tiene

# -------------------------------
# 4. Variable objetivo: Desercion
# -------------------------------
# Se calcula una probabilidad de desercion segun varios factores de riesgo
probabilidad_desercion = (
    (edad < 18) * 0.2 +
    (promedio_bachillerato < 3.0) * 0.3 +
    (notas_primer_semestre < 3.0) * 0.3 +
    (nivel_socioeconomico == 'Bajo') * 0.2 +
    (beca == 0) * 0.1 +
    (prestamo == 1) * 0.1 +
    np.random.normal(0, 0.05, n)  # ruido aleatorio
)

# Si la probabilidad es mayor a 0.5, se clasifica como "Si", de lo contrario "No"
desercion = np.where(probabilidad_desercion > 0.5, 'Si', 'No')

# -------------------------------
# 5. Construccion del DataFrame
# -------------------------------
datos = pd.DataFrame({
    'Edad': edad,
    'Genero': genero,
    'Origen': origen,
    'Promedio_Bachillerato': promedio_bachillerato,
    'Examen_Admision': examen_admision,
    'Notas_Primer_Semestre': notas_primer_semestre,
    'Nivel_Socioeconomico': nivel_socioeconomico,
    'Beca': beca,
    'Prestamo': prestamo,
    'Desercion': desercion
})

# -------------------------------
# 6. Introduccion de nulos y outliers
# -------------------------------

# Introducir valores nulos en algunas columnas (~5%)
for columna in ['Promedio_Bachillerato', 'Examen_Admision', 'Notas_Primer_Semestre']:
    datos.loc[datos.sample(frac=0.05).index, columna] = np.nan

# Introducir outliers (valores exagerados)
indices_outliers = np.random.choice(datos.index, 5, replace=False)
datos.loc[indices_outliers, 'Promedio_Bachillerato'] = 10   # fuera del rango normal (0–5)
datos.loc[indices_outliers, 'Examen_Admision'] = 200        # fuera del rango normal (0–100)

# -------------------------------
# 7. Exportar dataset a CSV
# -------------------------------
datos.to_csv("dataset_desercion_estudiantil.csv", index=False)

print("Dataset generado correctamente: dataset_desercion_estudiantil.csv")



# 📊 Dataset Sintético de Deserción Estudiantil

Este dataset fue generado de manera sintética para la **Actividad 1: Aprendizaje Supervisado vs No Supervisado** en la Universidad de la Costa.  
Su objetivo es simular datos de estudiantes para predecir el riesgo de deserción en el primer año académico, considerando variables demográficas, académicas y financieras.  

---

## 📝 Descripción del dataset

- **Registros:** 500 estudiantes  
- **Variables incluidas:**

| Columna               | Tipo        | Descripción |
|------------------------|-------------|-------------|
| Age                   | Entero      | Edad del estudiante (16–30 años) |
| Gender                | Categórica  | Género: Male, Female, Other |
| Origin                | Categórica  | Lugar de origen: Urban o Rural |
| High_School_Avg       | Decimal     | Promedio de notas de bachillerato (0–5, con algunos outliers ≥10) |
| Admission_Test        | Decimal     | Puntaje de examen de admisión (0–100, con algunos outliers ≥200) |
| First_Semester_Grades | Decimal     | Promedio de notas del primer semestre (0–5) |
| Socioeconomic_Level   | Categórica  | Nivel socioeconómico: Low, Medium, High |
| Scholarship           | Binaria     | 1 = Tiene beca, 0 = No tiene |
| Loan                  | Binaria     | 1 = Tiene préstamo, 0 = No tiene |
| Dropout               | Categórica  | Variable objetivo: Yes = desertó, No = continuó |

---

## ⚠️ Características especiales

1. **Valores nulos:**  
   Se introdujeron de forma aleatoria en `High_School_Avg`, `Admission_Test` y `First_Semester_Grades` (~5% de los registros).

2. **Outliers:**  
   - En `High_School_Avg` se añadieron valores ≥10 (cuando el rango normal es 0–5).  
   - En `Admission_Test` se añadieron valores ≥200 (cuando el rango normal es 0–100).  

3. **Variables categóricas:**  
   - `Gender`, `Origin`, `Socioeconomic_Level` fueron generadas con distribuciones realistas.  

4. **Variable objetivo:**  
   - `Dropout` se calculó con base en factores de riesgo (notas bajas, nivel socioeconómico bajo, falta de beca, préstamo, etc.) y un componente de aleatoriedad.  

---

## Proceso de generación

El dataset fue creado en Python usando las librerías `pandas` y `numpy`:  
1. Se generaron 500 registros de estudiantes.  
2. Se asignaron variables demográficas, académicas y financieras con distribuciones realistas.  
3. Se introdujeron valores nulos y outliers de forma controlada.  
4. Se construyó la variable `Dropout` según una probabilidad dependiente de los factores académicos y financieros.  

---

## 📂 Archivos en el repositorio

- `synthetic_student_dropout.csv` → El dataset en formato CSV.  
- `README.md` → Este archivo de descripción.  
- `generate_dropout_dataset.py` → Script en Python que genera el dataset.  

---

✍️ **Autores:** Grupo [X] – Universidad de la Costa  
      Kevin Diaz 
      Mauricio Carrillo
      Alexa Bolivar
      Antony rangel

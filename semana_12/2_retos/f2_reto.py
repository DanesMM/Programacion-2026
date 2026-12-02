"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path
import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

defunciones = datos["Defunciones"] #Serie de Defunciones para el cálculo del promedio, máximo y mínimo
total_defunciones = defunciones.sum()
promedio_defunciones = defunciones.mean()
max_defunciones = defunciones.max()
min_defunciones = defunciones.min()


filtro = ["Año" , "Defunciones"]
tabla = datos[filtro]
datos = None  #Limpiar la Tabla de datos


print(tabla.head())
print("Total de Defunciones: ", total_defunciones)
print(f"Promedio de Defunciones: {promedio_defunciones:.2f}")
print("Año con Más Defunciones: ", max_defunciones)
print("Año con Menos Defunciones: " , min_defunciones)

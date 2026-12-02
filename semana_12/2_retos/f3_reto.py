"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_mi_anio        el registro de mi año de nacimiento

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path
import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

filtro = datos["Año"] >= 2000
desde_mi_anio = datos[filtro]

print(desde_mi_anio,"\nCantidad Registros:" , len(desde_mi_anio))

filtro = datos["Defunciones"] > 25000
muchas_defunciones = datos[filtro]
print(muchas_defunciones, "\nCantidad Años: ", len(muchas_defunciones))

filtro = datos["Año"] ==2000
registro_mi_anio = datos[filtro]
print("Registro en mi Año: ", registro_mi_anio)
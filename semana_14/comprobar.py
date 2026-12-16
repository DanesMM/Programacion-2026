"""Comprobar la prueba · semana 14

Revisa SOLO que sus archivos se puedan abrir y que existan las funciones pedidas.
NO revisa si los resultados son correctos: eso lo califica el docente.

Uso (con la terminal en material_estudiante):
    python comprobar.py

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

from analisis import planta_record
from datos import preparar_datos

print("=" * 60)
print("SECCIÓN 3 · Pruebas: planta_record")
print("=" * 60)

datos = preparar_datos()
print("Datos cargados:", len(datos), "filas")
print()

print("--- Prueba 1 · Caso normal ---")
print("Entrada: año 2023")
r1 = planta_record(datos, 2023)
print("Esperado: Reventazón")
print("Obtenido:", r1)
print("¿Coinciden?:", "Sí" if r1 and r1[0] == "Reventazón" else "No")
print()

print("--- Prueba 2 · Caso límite ---")
print("Entrada: año 1999")
r2 = planta_record(datos, 1999)
print("Esperado: None")
print("Obtenido:", r2)
print("¿Coinciden?:", "Sí" if r2 is None else "No")
print()

print("--- Prueba 3 · Caso que podría fallar ---")
print("Entrada: año 2024")
r3 = planta_record(datos, 2024)
print("Esperado: Reventazón (no Garabito)")
print("Obtenido:", r3)
print("¿Coinciden?:", "Sí" if r3 and r3[0] == "Reventazón" else "No")
print()
print("Fin de las pruebas")
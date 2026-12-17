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
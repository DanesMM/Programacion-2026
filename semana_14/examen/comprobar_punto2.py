"""
Parte 2 del informe — Un año que llama la atención.
Ejecutar desde la carpeta examen:
    py comprobar_parte2.py
"""
from datos import preparar_datos
from fundamentos import a_gwh
print("=" * 60)
print("PARTE 2 · Un año que llama la atención")
print("=" * 60)
print()
datos = preparar_datos()
print("Datos cargados:", len(datos), "filas")
print()
# --- Energía total por año (GWh) ---
print("--- Energía total por año (GWh) ---")
por_anio_kwh = datos.groupby("Año")["Energia_Total"].sum().sort_index()
por_anio_gwh = {}
for anio, kwh in por_anio_kwh.items():
    gwh = a_gwh(float(kwh))
    por_anio_gwh[int(anio)] = gwh
    print(anio, "→", gwh, "GWh")
print()
# --- Año con menos energía y diferencia vs el siguiente ---
ordenado = sorted(por_anio_gwh.items(), key=lambda x: x[1])
anio_menor, gwh_menor = ordenado[0]
anio_siguiente, gwh_siguiente = ordenado[1]
diferencia = round(gwh_siguiente - gwh_menor, 1)
print("--- Respuestas de la Parte 2 ---")
print("Año con MENOS energía:", anio_menor, "(" + str(gwh_menor) + " GWh)")
print("Siguiente más bajo:", anio_siguiente, "(" + str(gwh_siguiente) + " GWh)")
print("Diferencia (GWh menos que el siguiente):", diferencia)
print()
# --- Tabla de plantas distintas y registros por año ---
print("--- Tabla: plantas por año ---")
print("Año   | Plantas distintas | Registros")
print("-" * 42)
for anio, grupo in datos.groupby("Año"):
    plantas = grupo["Planta"].nunique()
    registros = len(grupo)
    print(anio, " |", plantas, "              |", registros)
print()
print("=" * 60)
print("Listo. Usa estos números en el Word (Parte 2).")
print("=" * 60)
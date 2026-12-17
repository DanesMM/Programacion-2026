from datos import preparar_datos
from fundamentos import a_gwh

print("=== PASO 0: cargar datos ===")
datos = preparar_datos()
print("Filas cargadas:", len(datos))
print()

# Parámetros de mi cédula (último dígito 9)
anio = 2023
fuente = "Hídrica"
planta = "Peñas Blancas"
print("Mi dígito 9 → Año:", anio, "| Fuente:", fuente, "| Planta:", planta)
print()

print("=== PASO 1: filtrar MI año ===")
del_anio = datos[datos["Año"] == anio]
print("Filas del año", anio, ":", len(del_anio))
print()

print("=== CIFRA a): GWh de MI fuente en MI año ===")
de_fuente = del_anio[del_anio["Fuente"] == fuente]
energia_fuente = de_fuente["Energia_Total"].sum()
print("Suma kWh de", fuente, ":", energia_fuente)
print("a) en GWh (a_gwh):", a_gwh(energia_fuente))
print()

print("=== CIFRA b): porcentaje sobre el total del año ===")
total_anio = del_anio["Energia_Total"].sum()
print("Total kWh del año:", total_anio)
print("Total GWh del año:", a_gwh(total_anio))
porcentaje = round((energia_fuente / total_anio) * 100, 1)
print("b) porcentaje:", porcentaje)
print()

print("=== CIFRA c): GWh de MI planta en MI año ===")
de_planta = del_anio[del_anio["Planta"] == planta]
energia_planta = de_planta["Energia_Total"].sum()
print("Suma kWh de", planta, ":", energia_planta)
print("c) en GWh (a_gwh):", a_gwh(energia_planta))
print()

print("=== CIFRA d): puesto de MI planta en MI año ===")
ranking = (
    del_anio.groupby("Planta")["Energia_Total"]
    .sum()
    .sort_values(ascending=False)
)
print("Top 5 plantas:")
print(ranking.head(5))
puesto = list(ranking.index).index(planta) + 1
print("d) puesto de", planta, ":", puesto, "de", len(ranking))
# Método Push - Producción anticipada según pronóstico

# Inventario inicial
inventario = 10

# Pronóstico y demanda real para 5 días
pronostico = [25, 30, 20, 35, 25]
demanda_real = [30, 25, 40, 30, 20]

# Producción planificada según el pronóstico (Push)
produccion = pronostico.copy()

print("Día | Pronóstico | Producción | Demanda | Inventario final | Estado")
print("-------------------------------------------------------------------")

for dia in range(5):
    inventario += produccion[dia]  # se produce antes de atender la demanda
    demanda = demanda_real[dia]

    if inventario >= demanda:
        inventario -= demanda
        estado = "Sobrante"
    else:
        faltante = demanda - inventario
        inventario = 0
        estado = f"Faltante de {faltante}"

    print(f"{dia + 1:>3} | {pronostico[dia]:>10} | {produccion[dia]:>10} | {demanda:>8} | {inventario:>16} | {estado}")
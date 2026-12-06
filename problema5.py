# Función para calcular horas totales y clasificación
def calcular_jornada(trabajador):
    # Suma las horas de la semana (del día 1 al día 7)
    total_horas = sum(trabajador[1:8])
    
    # Verifica si hay sobretiempo
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    
    return total_horas, clasificacion


# Datos de los trabajadores: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes, Sábado, Domingo]
trabajadores = [
    ["Carlos Pérez", 8, 8, 8, 8, 8, 0, 0],
    ["María López", 9, 9, 8, 8, 8, 4, 0],
    ["Juan Gómez", 7, 7, 8, 8, 7, 0, 0]
]


# Mostrar resultados en pantalla
print("INFORME DE HORAS TRABAJADAS")
print("=" * 40)

for trabajador in trabajadores:
    total, clasificacion = calcular_jornada(trabajador)
    
    print(f"Trabajador: {trabajador[0]}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 40)
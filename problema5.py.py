trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 9, 9, 9, 9, 9],
    ["Pedro", 7, 8, 8, 8, 7],
    ["Ana", 10, 9, 9, 9, 9]
]

def calcular_jornada(trabajador):
    total_horas = sum(trabajador[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion

print("INFORME DE HORAS TRABAJADAS")

for trabajador in trabajadores:
    total, clasificacion = calcular_jornada(trabajador)

    print("Trabajador:", trabajador[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("--------------------------")
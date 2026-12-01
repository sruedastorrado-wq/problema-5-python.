
#NOMBRE:REGISTRO DE HORAS
#PROGRAMADOR:SERGIO ANDRES RUEDAS TORRADO
#CURSO:FUNDAMENTOS DE PROGRAMACION
#FECHA:01/12/2026

recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Marta", 7, 8, 8, 8, 7],
    ["Carlos", 10, 8, 9, 8, 8]
]

# Funcion para calcular y clasificar las horas
def calcular_jornada(recurso):

    nombre = recurso[0]
    total_horas = sum(recurso[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return nombre, total_horas, clasificacion


# Mostrar resultados
print("REGISTRO DE HORAS SEMANALES")
print("------------------------------------------")

for recurso in recursos:

    nombre, total, clasificacion = calcular_jornada(recurso)

    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("------------------------------------------")

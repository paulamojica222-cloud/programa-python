# Nombre:Maria Paula Mojica Gonzalez
# Grupo:213022_499
# Programa:Ingenieria de Sistemas 
# Codigo Fuente:Autoria
# Problema 5: Calcular las horas semanales de los recursos y clasificar la jornada laboral

# RF-01: Crear una matriz con 4 recursos
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

matriz = [
    ["Juan", 8, 8, 8, 8, 9],
    ["Maria", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 9],
    ["Laura", 7, 8, 8, 8, 7]
]

# RF-03: Función para calcular las horas semanales
def calcular_total(recurso):
    total = sum(recurso[1:])
    return total

# RF-04: Función para clasificar la jornada laboral
def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

# RF-05, RF-06, RF-07 y RF-08:
# Procesar los recursos y mostrar los resultados

print("==============================================================")
print("              REPORTE DE HORAS SEMANALES")
print("==============================================================")

print(f"{'Nombre':<12} {'Lunes':<8} {'Martes':<8} {'Miércoles':<12} {'Jueves':<8} {'Viernes':<9} {'Total':<8} {'Clasificación'}")
print("--------------------------------------------------------------")

for recurso in matriz:
    nombre = recurso[0]

    # Obtener las horas de cada día
    lunes = recurso[1]
    martes = recurso[2]
    miercoles = recurso[3]
    jueves = recurso[4]
    viernes = recurso[5]

    # Calcular el total de horas
    total = calcular_total(recurso)

    # Clasificar la jornada laboral
    clasificacion = clasificar_jornada(total)

    # Mostrar los resultados
    print(f"{nombre:<12} {lunes:<8} {martes:<8} {miercoles:<12} {jueves:<8} {viernes:<9} {total:<8} {clasificacion}")

print("==============================================================")
print("Proceso finalizado correctamente.")

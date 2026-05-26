# Nombre del estudiante: __Jenny_Janneth_Cristancho_Corredor__
# Grupo: __213022_418__
# Programa: __Ingenieria_electronica__
# Código fuente: Autoría propia

# Matriz de horas trabajadas
#        Lun Mar Mie Jue Vie
horas = [
    [8, 8, 10, 8, 10],   # Brayan
    [7, 8, 8, 7, 8],    # David
    [9, 9, 8, 9, 9],    # Sofia
    [8, 8, 9, 8, 8]     # Rene
]

# Lista de nombres
nombres = ["Brayan", "David", "Sofia", "Rene"]


# Función para calcular total y clasificación
def calcular_jornada(fila):
    total = sum(fila)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Recorrer la matriz
for i in range(len(horas)):

    total, clasificacion = calcular_jornada(horas[i])

    print("Recurso:", nombres[i])
    print("Horas trabajadas:", horas[i])
    print("Total semanal:", total)
    print("Clasificación:", clasificacion)
    print("----------------------------")
    
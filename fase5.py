
# PROBLEMA 1: SESIONES DE CLIENTES EN UNA PLATAFORMA DIGITAL
# ESTUDIANTE: Kevin Sanchez Marulanda
# CODIGO: 213022_555
# Matriz con los datos de las sesiones:
# [ID del Cliente, Duración en segundos, Número de clics]

sesiones = [
    [101, 220, 12],
    [102, 45, 2],
    [103, 150, 6],
    [104, 200, 5],
    [105, 50, 10],
    [106, 300, 15]
]


def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


def mostrar_informe(matriz):

    print("\n========== INFORME DE COMPROMISO DE CLIENTES ==========")
    print("ID del Cliente       Nivel de Compromiso")
    print("-------------------------------------------------------")

    for sesion in matriz:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<21} {nivel}")

    print("=======================================================")


mostrar_informe(sesiones)

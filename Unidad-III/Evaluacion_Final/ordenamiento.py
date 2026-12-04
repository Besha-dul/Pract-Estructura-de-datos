# Funcion para ordenar pacientes por edad
def ordenar_por_edad(pacientes):

    # Ordenar la lista de pacientes
    pacientes_ordenados = sorted(
        pacientes,
        key=lambda paciente: paciente.edad
    )

    return pacientes_ordenados


# Mostrar los pacientes ordenados
def mostrar_ordenados(pacientes):

    print("Pacientes ordenados por edad:")

    for paciente in pacientes:
        print(paciente.nombre, "-", paciente.edad, "años")

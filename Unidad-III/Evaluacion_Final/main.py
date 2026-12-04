
# Importar las clases y funciones
from modelos import Paciente, Medico, Expediente
from estructuras import ListaPacientes
from ordenamiento import ordenar_por_edad, mostrar_ordenados


# Crear pacientes
paciente1 = Paciente("Ana", 25, "Gripe")
paciente2 = Paciente("Luis", 40, "Diabetes")
paciente3 = Paciente("Carlos", 18, "Fiebre")


# Crear la lista de pacientes
lista = ListaPacientes()

# Agregar pacientes
lista.agregar(paciente1)
lista.agregar(paciente2)
lista.agregar(paciente3)


# Mostrar pacientes registrados
print("LISTA DE PACIENTES:")
lista.mostrar()


# Buscar un paciente
print("\nBUSCAR PACIENTE:")
resultado = lista.buscar("Luis")

if resultado:
    resultado.mostrar_datos()
else:
    print("Paciente no encontrado")


# Ordenar pacientes por edad
print("\nPACIENTES ORDENADOS:")
pacientes_ordenados = ordenar_por_edad(lista.pacientes)
mostrar_ordenados(pacientes_ordenados)


# Crear un medico
medico1 = Medico("Dr. Pedro", "Medicina general")

print("\nDATOS DEL MEDICO:")
medico1.mostrar_datos()


# Crear un expediente
expediente1 = Expediente("Ana", "Gripe")

print("\nEXPEDIENTE:")
expediente1.mostrar_expediente()


# Eliminar un paciente
print("\nELIMINAR PACIENTE:")
lista.eliminar("Carlos")


# Mostrar lista final
print("\nLISTA FINAL:")
lista.mostrar()

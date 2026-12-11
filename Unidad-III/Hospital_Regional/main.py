# main.py
# Sistema de consola para simular la atencion de un Hospital Regional.

from modelos import Paciente, Medico
from estructuras import (MatrizCamas, ListaSimple, ListaDoble,
                         ListaCircular, Cola, Pila)
from ordenamiento import copiar_pacientes, burbuja_por_edad, seleccion_por_prioridad


def cargar_datos(cola, medicos, insumos):
    """Carga 10 pacientes, medicos e insumos para facilitar la demostracion."""
    cola.enqueue(Paciente("P001", "Ana Lopez", 25, "Gripe", 2))
    cola.enqueue(Paciente("P002", "Luis Perez", 40, "Diabetes", 1))
    cola.enqueue(Paciente("P003", "Carlos Ruiz", 18, "Fiebre", 3))
    cola.enqueue(Paciente("P004", "Maria Torres", 32, "Fractura", 1))
    cola.enqueue(Paciente("P005", "Jose Garcia", 56, "Hipertension", 2))
    cola.enqueue(Paciente("P006", "Sofia Cruz", 21, "Alergia", 3))
    cola.enqueue(Paciente("P007", "Pedro Diaz", 65, "Neumonia", 1))
    cola.enqueue(Paciente("P008", "Elena Flores", 29, "Infeccion", 2))
    cola.enqueue(Paciente("P009", "Raul Gomez", 47, "Dolor abdominal", 2))
    cola.enqueue(Paciente("P010", "Diana Morales", 36, "Migraña", 3))

    #Craamos un objeto meico y se agregar a la lista circular de medicos 
    medicos.insertar(Medico("Dra. Laura Sanchez", "Medicina general"))
    medicos.insertar(Medico("Dr. Miguel Herrera", "Urgencias"))
    medicos.insertar(Medico("Dra. Elena Rojas", "Pediatria"))

    #Agregamos cuatro suministros a la pila de insumos
    insumos.push("Gasas")
    insumos.push("Guantes")
    insumos.push("Jeringas")
    insumos.push("Vendas")


def mostrar_menu():
    print("\n========== HOSPITAL REGIONAL ==========")
    print("1. Mostrar cola de urgencias")
    print("2. Atender siguiente paciente")
    print("3. Registrar paciente nuevo")
    print("4. Mostrar matriz de camas")
    print("5. Mostrar pacientes internados")
    print("6. Buscar paciente internado")
    print("7. Dar de alta a un paciente")
    print("8. Mostrar historial de altas")
    print("9. Mostrar medicos y turno actual")
    print("10. Mostrar insumos")
    print("11. Utilizar un insumo")
    print("12. Reporte: ordenar internados por edad (Burbuja)")
    print("13. Reporte: ordenar internados por prioridad (Seleccion)")
    print("14. Mostrar internados en orden inverso")
    print("15. Mostrar resumen del hospital")
    print("0. Salir")


def atender_paciente(cola, camas, internados, medicos):
    if cola.is_empty(): #comprueba si hay pacienetes en la cola de urgencias 
        print("No hay pacientes en espera.")
        return

    if camas.contar_libres() == 0: #comprueba si hay camas disponibles en el hospital
        print("No hay camas disponibles. El paciente permanece en la cola.")
        return

    paciente = cola.dequeue()  #atiende al paciente 
    medico = medicos.siguiente_medico() #se le asigna un medico 
    if medico is None:
        print("No hay medicos disponibles.")
        cola.enqueue(paciente)
        return

    paciente.medico = medico.nombre
    camas.asignar_cama(paciente)
    internados.insertar_final(paciente)
    print("\nPaciente atendido y hospitalizado correctamente.")
    paciente.mostrar_datos()
    print("Medico asignado:", medico.nombre)


def registrar_paciente(cola):
    print("\n--- REGISTRO DE PACIENTE ---")
    identificador = input("ID del paciente (ej. P011): ").strip().upper()
    nombre = input("Nombre: ").strip()

    #Comprueba los ddatos obligatorios, si no se ingresan, se muestra un mensaje y se retorna
    if identificador == "" or nombre == "":
        print("El ID y el nombre son obligatorios.")
        return

    edad = leer_entero("Edad: ", 0, 120)
    enfermedad = input("Enfermedad o motivo de consulta: ").strip()
    prioridad = leer_entero("Prioridad (1 urgente, 2 media, 3 baja): ", 1, 3)

    #se comprueba que haya motivo de consulta 
    if enfermedad == "":
        print("Debes escribir el motivo de consulta.")
        return

    #se crea el paciente y se agrega a la cola de urgencias
    cola.enqueue(Paciente(identificador, nombre, edad, enfermedad, prioridad))
    print("Paciente agregado a la cola de urgencias.")


def leer_entero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))
            if minimo <= numero <= maximo:
                return numero
            print("Ingresa un numero entre", minimo, "y", maximo)
        except ValueError:
            print("Dato no valido. Escribe un numero entero.")

#busca a un pacienta ya hospitalizado 
def buscar_internado(internados):
    identificador = input("Escribe el ID del paciente: ").strip().upper()
    paciente = internados.buscar(identificador)
    if paciente is None:
        print("No se encontro ese paciente entre los internados.")
    else:
        paciente.mostrar_datos()

#registra el alta de un paciente, libera la cama y lo agrega al historial de altas
def dar_alta(camas, internados, altas):
    identificador = input("ID del paciente que recibira el alta: ").strip().upper()
    paciente = internados.buscar(identificador)
    if paciente is None:
        print("No se encontro al paciente internado.")
        return

    camas.liberar_cama(paciente)
    internados.eliminar(identificador) 
    altas.insertar_final(paciente)
    print("Alta registrada. La cama quedo disponible.")
    print("El paciente se agrego al historial de altas.")


#muestra los pacientes internados ordenados por edad de menor a mayor
def reporte_edad(internados):
    copia = copiar_pacientes(internados)
    burbuja_por_edad(copia)
    print("\n--- INTERNADOS ORDENADOS POR EDAD (MENOR A MAYOR) ---")
    copia.mostrar("edad")

#muestra los pacientes internados ordenados por prioridad de mayor a menor
def reporte_prioridad(internados):
    copia = copiar_pacientes(internados)
    seleccion_por_prioridad(copia)
    print("\n--- INTERNADOS ORDENADOS POR PRIORIDAD (1 ES MAS URGENTE) ---")
    copia.mostrar("prioridad")

#muestra un resumen del hospita 
def resumen(cola, internados, altas, camas):
    print("\n--- RESUMEN DEL HOSPITAL ---")
    print("Pacientes en espera:", cola.cantidad())
    print("Pacientes internados:", internados.contar())
    print("Pacientes dados de alta:")
    total_altas = 0
    actual = altas.primero
    while actual is not None:
        total_altas += 1
        actual = actual.siguiente
    print(total_altas)
    print("Camas libres:", camas.contar_libres())

#inicia el sistema y permite conectar con sus componentes 
def main():
    camas = MatrizCamas(3, 4)
    cola = Cola()
    internados = ListaDoble()
    altas = ListaSimple()
    medicos = ListaCircular()
    insumos = Pila()

    cargar_datos(cola, medicos, insumos)

    print("Bienvenido al sistema de simulacion del Hospital Regional.")
    print("Se cargaron 10 pacientes de prueba, 3 medicos y 4 insumos.")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion: ").strip()

        try:
            if opcion == "1":
                cola.mostrar()
            elif opcion == "2":
                atender_paciente(cola, camas, internados, medicos)
            elif opcion == "3":
                registrar_paciente(cola)
            elif opcion == "4":
                camas.mostrar()
            elif opcion == "5":
                internados.mostrar()
            elif opcion == "6":
                buscar_internado(internados)
            elif opcion == "7":
                dar_alta(camas, internados, altas)
            elif opcion == "8":
                altas.mostrar()
            elif opcion == "9":
                medicos.mostrar()
                medico = medicos.actual.dato if medicos.actual is not None else None
                if medico is not None:
                    print("Siguiente medico del turno:", medico.nombre)
            elif opcion == "10":
                insumos.mostrar()
                if not insumos.is_empty():
                    print("Insumo en el tope:", insumos.peek())
            elif opcion == "11":
                insumo = insumos.pop()
                if insumo is None:
                    print("No hay insumos disponibles.")
                else:
                    print("Se utilizo:", insumo)
            elif opcion == "12":
                reporte_edad(internados)
            elif opcion == "13":
                reporte_prioridad(internados)
            elif opcion == "14":
                internados.mostrar_inverso()
            elif opcion == "15":
                resumen(cola, internados, altas, camas)
            elif opcion == "0":
                print("Gracias por utilizar el sistema del Hospital Regional.")
                break
            else:
                print("Opcion no valida. Intenta nuevamente.")
        except Exception as error:
            print("Ocurrio un problema al realizar la operacion:", error)


if __name__ == "__main__":
    main()

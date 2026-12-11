# modelos.py
# Clases que representan los elementos principales del hospital.

class Paciente:
    def __init__(self, identificador, nombre, edad, enfermedad, prioridad):
        #atributos del paciente 
        self.identificador = identificador
        self.nombre = nombre
        self.edad = edad
        self.enfermedad = enfermedad
        self.prioridad = prioridad
        self.piso = None
        self.habitacion = None
        self.cama = None
        self.medico = None

    #metodo para mostrar los datos del paciente
    def mostrar_datos(self):
        print("ID:", self.identificador)
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Enfermedad:", self.enfermedad)
        print("Prioridad:", self.prioridad)

        #muestra la ubicacion del paciente si ya fue hospitalizado y el medico asignado si ya tiene uno 
        if self.piso is not None:
            print("Ubicacion: Piso", self.piso, "- Habitacion", self.habitacion,
                  "- Cama", self.cama)
        if self.medico is not None:
            print("Medico asignado:", self.medico)


class Medico:

    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

    #Muestra el nombre y la especialidad del medico
    def mostrar_datos(self):
        print(self.nombre, "-", self.especialidad)


class Expediente:
    def __init__(self, paciente, diagnostico):
        self.paciente = paciente
        self.diagnostico = diagnostico

    #muestra el nombre del paciente y su diagnostico
    def mostrar_expediente(self):
        print("Expediente de:", self.paciente.nombre)
        print("Diagnostico:", self.diagnostico)


# Clase para representar a un paciente
class Paciente:
    def __init__(self, nombre, edad, enfermedad):
        self.nombre = nombre
        self.edad = edad
        self.enfermedad = enfermedad

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Enfermedad:", self.enfermedad)


# Clase para representar a un medico
class Medico:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

    def mostrar_datos(self):
        print("Medico:", self.nombre)
        print("Especialidad:", self.especialidad)


# Clase para representar un expediente
class Expediente:
    def __init__(self, paciente, diagnostico):
        self.paciente = paciente
        self.diagnostico = diagnostico

    def mostrar_expediente(self):
        print("Paciente:", self.paciente)
        print("Diagnostico:", self.diagnostico)

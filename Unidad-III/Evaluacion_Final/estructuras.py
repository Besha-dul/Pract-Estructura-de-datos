# Lista para guardar pacientes
class ListaPacientes:
    def __init__(self):
        self.pacientes = []

    # Agregar un paciente
    def agregar(self, paciente):
        self.pacientes.append(paciente)

    # Mostrar todos los pacientes
    def mostrar(self):
        for paciente in self.pacientes:
            print(paciente.nombre)

    # Buscar un paciente por nombre
    def buscar(self, nombre):
        for paciente in self.pacientes:
            if paciente.nombre == nombre:
                return paciente

        return None

    # Eliminar un paciente
    def eliminar(self, nombre):
        for paciente in self.pacientes:
            if paciente.nombre == nombre:
                self.pacientes.remove(paciente)
                print("Paciente eliminado")
                return

        print("Paciente no encontrado")

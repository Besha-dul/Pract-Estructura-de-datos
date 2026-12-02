class Estacion:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sig = None  # Estacion siguiente
        self.ant = None  # Estacion anterior


class LineaMetro:
    def __init__(self):
        self.cabeza = None
        self.actual = None  # Posicion actual del tren

    def agregar_estacion(self, nombre):
        nueva = Estacion(nombre)
        if not self.cabeza:
            self.cabeza = nueva
            self.actual = nueva
            print(f"Tren iniciado en la terminal: {self.actual.nombre}")
            return

        # Recorrer hasta la última estacion
        temp = self.cabeza
        while temp.sig:
            temp = temp.sig

        # Conexion en ambas direcciones
        temp.sig = nueva
        nueva.ant = temp
        print(f"Estacion agregada: {nombre}")

    def avanzar(self):
        if self.actual and self.actual.sig:
            self.actual = self.actual.sig
            print(f"Avanzando a: {self.actual.nombre}")
        else:
            print("Llegaste a la estacion final de la línea")

    def retroceder(self):
        if self.actual and self.actual.ant:
            self.actual = self.actual.ant
            print(f"Retrocediendo a: {self.actual.nombre}")
        else:
            print("Estas en la primera estacion de la línea")


# --- Uso del Metro ---
metro = LineaMetro()

# Crear la linea de metro
metro.agregar_estacion("Estacion Central")
metro.agregar_estacion("Estacion Universidad")
metro.agregar_estacion("Estacion Aeropuerto")

# Mover el tren
metro.avanzar()     # Avanza a: Estacion Universidad
metro.avanzar()     # Avanza a: Estacion Aeropuerto
metro.avanzar()     # Avisa que llego a la estacion final
metro.retroceder()  # Retrocediendo a: Estacion Universidad

# estructuras.py
# Implementacion propia de las estructuras solicitadas.
# No se utilizan append(), pop(), sort(), sorted() ni collections.

from nodos import NodoSimple, NodoDoble


class MatrizCamas:
    """Matriz fija de pisos por habitaciones. Cada celda representa una cama."""

    def __init__(self, pisos, habitaciones):
        self.pisos = pisos
        self.habitaciones = habitaciones
        # La matriz es la unica estructura donde se permiten listas de Python.
        self.camas = [[None for columna in range(habitaciones)]
                      for fila in range(pisos)]

    def asignar_cama(self, paciente):
        for fila in range(self.pisos):
            for columna in range(self.habitaciones):
                if self.camas[fila][columna] is None:
                    self.camas[fila][columna] = paciente
                    paciente.piso = fila + 1
                    paciente.habitacion = columna + 1
                    paciente.cama = 1
                    return True
        return False

    def liberar_cama(self, paciente):
        for fila in range(self.pisos):
            for columna in range(self.habitaciones):
                if self.camas[fila][columna] is not None:
                    if self.camas[fila][columna].identificador == paciente.identificador:
                        self.camas[fila][columna] = None
                        paciente.piso = None
                        paciente.habitacion = None
                        paciente.cama = None
                        return True
        return False

    def mostrar(self):
        print("\n--- MATRIZ DE CAMAS ---")
        for fila in range(self.pisos):
            print("Piso", fila + 1, end=": ")
            for columna in range(self.habitaciones):
                paciente = self.camas[fila][columna]
                if paciente is None:
                    print("[Libre]", end=" ")
                else:
                    print("[" + paciente.nombre + "]", end=" ")
            print()

    def contar_libres(self):
        libres = 0
        for fila in range(self.pisos):
            for columna in range(self.habitaciones):
                if self.camas[fila][columna] is None:
                    libres += 1
        return libres


class ListaSimple:
    """Lista simple para guardar pacientes que ya recibieron el alta."""

    def __init__(self):
        self.primero = None

    def insertar_inicio(self, dato):
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.primero
        self.primero = nuevo

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.primero is None:
            self.primero = nuevo
            return
        actual = self.primero
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo

    def buscar(self, identificador):
        actual = self.primero
        while actual is not None:
            if actual.dato.identificador == identificador:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar(self, identificador):
        actual = self.primero
        anterior = None
        while actual is not None:
            if actual.dato.identificador == identificador:
                if anterior is None:
                    self.primero = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def mostrar(self):
        print("\n--- HISTORIAL DE ALTAS ---")
        actual = self.primero
        if actual is None:
            print("No hay pacientes dados de alta.")
            return
        while actual is not None:
            print(actual.dato.identificador, "-", actual.dato.nombre)
            actual = actual.siguiente


class ListaDoble:
    """Lista doble para administrar pacientes actualmente internados."""

    def __init__(self):
        self.primero = None
        self.ultimo = None

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato)
        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo
        else:
            nuevo.anterior = self.ultimo
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo

    def buscar(self, identificador):
        actual = self.primero
        while actual is not None:
            if actual.dato.identificador == identificador:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar(self, identificador):
        actual = self.primero
        while actual is not None:
            if actual.dato.identificador == identificador:
                if actual.anterior is None:
                    self.primero = actual.siguiente
                else:
                    actual.anterior.siguiente = actual.siguiente

                if actual.siguiente is None:
                    self.ultimo = actual.anterior
                else:
                    actual.siguiente.anterior = actual.anterior
                return True
            actual = actual.siguiente
        return False

    def mostrar(self):
        print("\n--- PACIENTES INTERNADOS (IDA) ---")
        actual = self.primero
        if actual is None:
            print("No hay pacientes internados.")
            return
        while actual is not None:
            print(actual.dato.identificador, "-", actual.dato.nombre,
                  "| Piso:", actual.dato.piso,
                  "| Medico:", actual.dato.medico)
            actual = actual.siguiente

    def mostrar_inverso(self):
        print("\n--- PACIENTES INTERNADOS (REGRESO) ---")
        actual = self.ultimo
        if actual is None:
            print("No hay pacientes internados.")
            return
        while actual is not None:
            print(actual.dato.identificador, "-", actual.dato.nombre)
            actual = actual.anterior

    def contar(self):
        total = 0
        actual = self.primero
        while actual is not None:
            total += 1
            actual = actual.siguiente
        return total


class ListaCircular:
    """Lista circular de medicos con un apuntador al medico del turno."""

    def __init__(self):
        self.primero = None
        self.actual = None

    def insertar(self, medico):
        nuevo = NodoSimple(medico)
        if self.primero is None:
            self.primero = nuevo
            nuevo.siguiente = nuevo
            self.actual = nuevo
        else:
            ultimo = self.primero
            while ultimo.siguiente != self.primero:
                ultimo = ultimo.siguiente
            ultimo.siguiente = nuevo
            nuevo.siguiente = self.primero

    def siguiente_medico(self):
        if self.actual is None:
            return None
        medico = self.actual.dato
        self.actual = self.actual.siguiente
        return medico

    def mostrar(self):
        print("\n--- MEDICOS EN ROTACION ---")
        if self.primero is None:
            print("No hay medicos registrados.")
            return
        actual = self.primero
        while True:
            print(actual.dato.nombre, "-", actual.dato.especialidad)
            actual = actual.siguiente
            if actual == self.primero:
                break


class Cola:
    """Cola FIFO para pacientes que esperan atencion."""

    def __init__(self):
        self.frente = None
        self.final = None

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    def dequeue(self):
        if self.is_empty():
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return dato

    def peek(self):
        if self.is_empty():
            return None
        return self.frente.dato

    def mostrar(self):
        print("\n--- COLA DE URGENCIAS ---")
        actual = self.frente
        if actual is None:
            print("No hay pacientes esperando.")
            return
        while actual is not None:
            print(actual.dato.identificador, "-", actual.dato.nombre,
                  "| Prioridad:", actual.dato.prioridad)
            actual = actual.siguiente

    def cantidad(self):
        total = 0
        actual = self.frente
        while actual is not None:
            total += 1
            actual = actual.siguiente
        return total


class Pila:
    """Pila LIFO para controlar insumos medicos."""

    def __init__(self):
        self.tope = None

    def is_empty(self):
        return self.tope is None

    def push(self, dato):
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo

    def pop(self):
        if self.is_empty():
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        return dato

    def peek(self):
        if self.is_empty():
            return None
        return self.tope.dato

    def mostrar(self):
        print("\n--- INSUMOS (DEL ULTIMO AGREGADO AL PRIMERO) ---")
        actual = self.tope
        if actual is None:
            print("No hay insumos registrados.")
            return
        while actual is not None:
            print("-", actual.dato)
            actual = actual.siguiente

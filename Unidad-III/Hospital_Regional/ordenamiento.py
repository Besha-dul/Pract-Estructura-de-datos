# ordenamiento.py
# Dos algoritmos propios. Trabajan sobre una copia enlazada de pacientes.
# No utilizan sort() ni sorted().

from nodos import NodoSimple


class ListaParaOrdenar:
    def __init__(self):
        self.primero = None

    def agregar(self, paciente):
        nuevo = NodoSimple(paciente)
        if self.primero is None:
            self.primero = nuevo
        else:
            actual = self.primero
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def mostrar(self, criterio):
        actual = self.primero
        if actual is None:
            print("No hay pacientes para mostrar.")
            return
        while actual is not None:
            paciente = actual.dato
            if criterio == "edad":
                print(paciente.identificador, "-", paciente.nombre,
                      "| Edad:", paciente.edad)
            else:
                print(paciente.identificador, "-", paciente.nombre,
                      "| Prioridad:", paciente.prioridad)
            actual = actual.siguiente


def copiar_pacientes(lista_doble):
    """Crea una lista enlazada temporal con los pacientes internados."""
    copia = ListaParaOrdenar()
    actual = lista_doble.primero
    while actual is not None:
        copia.agregar(actual.dato)
        actual = actual.siguiente
    return copia


def burbuja_por_edad(lista):
    """Ordena de menor a mayor edad intercambiando los datos de los nodos."""
    if lista.primero is None:
        return
    cambio = True
    while cambio:
        cambio = False
        actual = lista.primero
        while actual.siguiente is not None:
            if actual.dato.edad > actual.siguiente.dato.edad:
                temporal = actual.dato
                actual.dato = actual.siguiente.dato
                actual.siguiente.dato = temporal
                cambio = True
            actual = actual.siguiente


def seleccion_por_prioridad(lista):
    """Ordena de prioridad 1 (mas urgente) a prioridad 3."""
    inicio = lista.primero
    while inicio is not None:
        menor = inicio
        actual = inicio.siguiente
        while actual is not None:
            if actual.dato.prioridad < menor.dato.prioridad:
                menor = actual
            actual = actual.siguiente
        if menor != inicio:
            temporal = inicio.dato
            inicio.dato = menor.dato
            menor.dato = temporal
        inicio = inicio.siguiente

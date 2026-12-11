# nodos.py
# En este archivo se definen los nodos que utilizan las estructuras.

class NodoSimple:
    """Nodo con un dato y una referencia al siguiente nodo."""

    #creamos el constructor de la clase NodoSimple
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class NodoDoble:
    """Nodo con un dato y referencias al nodo anterior y al siguiente."""

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None

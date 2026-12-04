class NodoSimple:
    """
    Nodo para estructuras simplemente enlazadas.
    Guarda un dato y una referencia al siguiente nodo.
    """

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class NodoDoble:
    """
    Nodo para estructuras doblemente enlazadas.
    Guarda un dato y referencias al nodo anterior y siguiente.
    """

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None

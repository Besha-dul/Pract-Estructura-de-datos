class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None


def insertar(raiz, valor):
    if raiz is None:
        return Nodo(valor)
    if valor < raiz.valor:
        raiz.izq = insertar(raiz.izq, valor)
    else:
        raiz.der = insertar(raiz.der, valor)
    return raiz


def mostrar(raiz):
    if raiz:
        mostrar(raiz.izq)
        print(raiz.valor, end=" ")
        mostrar(raiz.der)


# Uso
raiz = None
for num in:
    raiz = insertar(raiz, num)

mostrar(raiz)  # Imprime: 3 5 7 10 15

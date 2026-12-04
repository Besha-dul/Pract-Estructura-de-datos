from nodos import NodoSimple, NodoDoble

# Crear un nodo simple
paciente1 = NodoSimple("Paciente Ana")

# Crear otro nodo simple
paciente2 = NodoSimple("Paciente Luis")

# Conectar los nodos
paciente1.siguiente = paciente2

print("Lista simple:")
print(paciente1.dato)
print(paciente1.siguiente.dato)


# Crear un nodo doble
paciente3 = NodoDoble("Paciente Carlos")
paciente4 = NodoDoble("Paciente María")

# Conectar los nodos
paciente3.siguiente = paciente4
paciente4.anterior = paciente3

print("\nLista doble:")
print(paciente3.dato)
print(paciente3.siguiente.dato)
print(paciente4.anterior.dato)

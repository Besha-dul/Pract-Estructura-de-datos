
def maxima_profundidad(comentarios):

    # CASO BASE
    if not comentarios:
        return 0

    maxima = 0

    # RECORRER ELEMENTOS
    for elem in comentarios:

        if isinstance(elem, list):

            profundidad = 1 + maxima_profundidad(elem)

        else:

            profundidad = 1

        if profundidad > maxima:
            maxima = profundidad

    return maxima


# PROGRAMA PRINCIPAL
hilo = [
    "Comentario 1",
    ["Respuesta 1.1", ["Respuesta 1.1.1"]],
    "Comentario 2"
]

resultado = maxima_profundidad(hilo)

print("Profundidad:", resultado)

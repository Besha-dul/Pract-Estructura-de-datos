
def calcular_saldo_final(depositos, tasa_interes):

    # CASO BASE
    if len(depositos) == 0:
        return 0.0

    # CASO RECURSIVO
    return (
        calcular_saldo_final(depositos[:-1], tasa_interes)
        + depositos[-1]
    ) * (1 + tasa_interes)


# PROGRAMA PRINCIPAL
depositos = [1000, 2000, 1500]
tasa_interes = 0.05

resultado = calcular_saldo_final(depositos, tasa_interes)

print("Saldo final:", round(resultado, 2))

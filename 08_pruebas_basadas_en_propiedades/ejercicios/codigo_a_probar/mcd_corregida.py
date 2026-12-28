def mcd(a, b):
    # El MCD no está definido cuando ambos a y b son cero
    # La función exige que al menos uno de ellos sea distinto de cero
    assert a != 0 or b != 0
    # Obtenemos los valores absolutos de a y b
    a, b = abs(a), abs(b)
    # Ordenamos sus valores absolutos, el menor primero
    a, b = min(a, b), max(a, b)
    if a == 0:  # Si a es cero, el MCD es b
        return b
    while b % a != 0:  # Mientras a no divida exactamente a b:
        # Actualizamos los valores de a y b
        a, b = b % a, a
    return a  # Devolvemos el MCD

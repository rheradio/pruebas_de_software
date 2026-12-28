def mcd(a, b):
    # Obtenemos los valores absolutos de a y b
    a, b = abs(a), abs(b)
    # Ordenamos sus valores absolutos, el menor primero
    a, b = min(a, b), max(a, b)
    while b % a != 0:  # Mientras a no divida exactamente a b:
        # Actualizamos los valores de a y b
        a, b = b % a, a
    return a  # Devolvemos el MCD

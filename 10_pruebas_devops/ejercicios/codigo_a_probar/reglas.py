def coincide(regla, datos):
    for i, patron in enumerate(regla):
        if patron != "*" and patron != datos[i]:
            return False
    return True

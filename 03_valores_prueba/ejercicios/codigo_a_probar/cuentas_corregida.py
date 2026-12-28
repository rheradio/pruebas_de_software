def crear_cuenta(usuario, clave):
    if not 3 <= len(usuario) <= 15:
        raise ValueError("El usuario debe tener entre 3 y 15 caracteres")
    if len(clave) < 8:
        raise ValueError("La clave debe tener al menos 8 caracteres")
    return {"usuario": usuario}

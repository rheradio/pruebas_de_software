def precio_maleta(peso):
    if peso <= 10:
        return 0
    if peso <= 23:
        return 25
    if peso <= 32:
        return 60
    raise ValueError("No se admiten maletas de más de 32 kg")

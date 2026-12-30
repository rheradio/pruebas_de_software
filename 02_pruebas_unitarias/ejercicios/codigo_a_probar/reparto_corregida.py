def repartir(centimos, personas):
    assert centimos >= 0 and personas > 0
    cuota, sobran = divmod(centimos, personas)
    partes = [cuota + 1] * sobran + [cuota] * (personas - sobran)
    assert len(partes) == personas
    assert sum(partes) == centimos and max(partes) - min(partes) <= 1
    return partes

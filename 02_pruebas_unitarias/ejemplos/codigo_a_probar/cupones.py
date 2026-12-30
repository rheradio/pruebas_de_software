from datetime import date

ULTIMO_DIA = date(2030, 12, 31)

def cupon_valido():
    return date.today() <= ULTIMO_DIA

def cupon_valido_en(dia):
    return dia <= ULTIMO_DIA

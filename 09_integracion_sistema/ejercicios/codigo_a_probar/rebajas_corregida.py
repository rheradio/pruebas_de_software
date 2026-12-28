from datetime import date

def precio_final(precio, hoy=None):
    hoy = hoy or date.today()
    if (hoy.month == 1 and hoy.day >= 7) or hoy.month == 7:
        return round(precio * 0.8, 2)
    return precio

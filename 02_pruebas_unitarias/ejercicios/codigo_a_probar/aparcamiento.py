from math import ceil

def tarifa(minutos):
    if minutos <= 30:
        return 0
    return min(2 * ceil(minutos / 60), 15)

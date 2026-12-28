def nota_final(teoria, practica, con_retraso):
    nota = 0.7 * teoria + 0.3 * practica
    if con_retraso:
        nota = nota - 1
    if nota < 0:
        nota = 0
    return round(nota, 1)

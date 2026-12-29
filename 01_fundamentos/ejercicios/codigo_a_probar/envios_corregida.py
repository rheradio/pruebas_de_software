PROVINCIAS_INSULARES = ["Baleares", "Las Palmas", "Santa Cruz de Tenerife"]


def gastos_de_envio(provincia):
    return 9 if provincia in PROVINCIAS_INSULARES else 5

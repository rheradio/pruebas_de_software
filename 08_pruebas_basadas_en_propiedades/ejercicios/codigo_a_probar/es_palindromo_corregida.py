def es_palindromo(cadena):
    # elimina todos los espacios de la cadena
    cadena = cadena.replace(" ", "")
    # si la cadena tiene cero o una letra, es un palíndromo
    if len(cadena) <= 1:
        return True
    else:
        # compara la primera y la última letra de la cadena
        # si son diferentes, no es un palíndromo
        if cadena[0] != cadena[-1]:
            return False
        else:  # si son iguales
            # elimina la primera y la última letra de la cadena
            cadena = cadena[1:-1]
            # vuelve a llamar recursivamente a la función con
            # esta cadena "reducida"
            return es_palindromo(cadena)

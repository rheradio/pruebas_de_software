from unicodedata import normalize

def texto_admitido(texto, con_icono):
    texto = normalize("NFC", texto).strip()
    maximo = 25 if con_icono else 30
    return 0 < len(texto) <= maximo

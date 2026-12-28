def con_bucle(textos):
    largos = []
    for t in textos:
        if len(t) > 25:
            largos.append(t.lower())
    return largos

def con_comprension(textos):
    return [t.lower() for t in textos if len(t) > 25]

def test_son_equivalentes():
    textos = ["Begoña", "Colegio Miguel de Cervantes"]
    assert con_bucle(textos) == ["colegio miguel de cervantes"]
    assert con_comprension(textos) == ["colegio miguel de cervantes"]

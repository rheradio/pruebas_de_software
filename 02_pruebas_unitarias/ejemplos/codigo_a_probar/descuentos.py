def aplicar_descuento(centimos, porcentaje):
    assert centimos >= 0 and 0 <= porcentaje <= 100    # precondición
    resultado = centimos - centimos * porcentaje // 100
    assert 0 <= resultado <= centimos                  # poscondición
    return resultado

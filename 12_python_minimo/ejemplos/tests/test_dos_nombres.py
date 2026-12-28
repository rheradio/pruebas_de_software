def test_dos_nombres():
    original = [3, 1, 2]
    otra = original
    copia = original[:]
    otra.append(5)
    assert original == [3, 1, 2, 5]
    assert copia == [3, 1, 2]
    assert sorted(copia) == [1, 2, 3]
    assert copia.sort() is None
    assert copia == [1, 2, 3]

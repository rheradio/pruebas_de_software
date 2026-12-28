import pytest
from codigo_a_probar.media_dos_cambios import media

@pytest.mark.parametrize("a, b, esperado", [(5, 3, 4), (4, 2, 3)])
def test_media(a, b, esperado):
    assert media(a, b) == esperado

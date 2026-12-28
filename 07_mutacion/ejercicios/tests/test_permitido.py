import pytest
from codigo_a_probar.acceso import acceso_permitido

@pytest.mark.parametrize("empleado, minuto, dia, codigo, auditor", [
    (True, 540, 1, False, False),
    (True, 1020, 5, False, False),
    (True, 0, 7, True, False),
    (False, 540, 6, False, True),
    (False, 1020, 7, False, True),
])
def test_permitido(empleado, minuto, dia, codigo, auditor):
    assert acceso_permitido(empleado, minuto, dia, codigo, auditor)

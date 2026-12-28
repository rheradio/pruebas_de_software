from codigo_a_probar.acceso_corregida import acceso_permitido
from tests.casos_acts import lee_casos, resume
from pytest import mark

@mark.parametrize(
    "empleado, minuto, dia, codigo, auditor",
    [
        # Regla 1: empleado, en horario y en día laborable
        (True, 540, 1, False, False),
        (True, 1020, 5, False, False),
        # Regla 2: empleado con código de autorización
        (True, 0, 7, True, False),
        # Regla 3: auditor, en horario
        (False, 540, 6, False, True),
        (False, 1020, 7, False, True),
    ],
)
def test_permitido(empleado, minuto, dia, codigo, auditor):
    assert acceso_permitido(empleado, minuto, dia, codigo, auditor)

@mark.parametrize("caso", lee_casos("acceso_denegado_t3.csv"), ids=resume)
def test_denegado(caso):
    assert not acceso_permitido(**caso)

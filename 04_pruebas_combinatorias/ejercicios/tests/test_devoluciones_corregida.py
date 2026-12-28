from codigo_a_probar.devoluciones_corregida import se_admite
from tests.casos_acts import lee_casos, resume
from pytest import mark

@mark.parametrize(
    "dias, abierto, personalizado, socio, defectuoso",
    [
        (14, False, False, False, False),  # regla 1
        (30, True, False, True, False),    # regla 2
        (1095, True, True, False, True),   # regla 3
    ],
)
def test_admitida(dias, abierto, personalizado, socio, defectuoso):
    assert se_admite(dias, abierto, personalizado, socio, defectuoso)

@mark.parametrize("caso", lee_casos("devolucion_rechazada_t3.csv"), ids=resume)
def test_rechazada(caso):
    assert not se_admite(**caso)

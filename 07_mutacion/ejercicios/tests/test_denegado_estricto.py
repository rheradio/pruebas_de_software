import pytest
from codigo_a_probar.acceso import acceso_permitido
from tests.casos_acts import lee_casos, resume

@pytest.mark.parametrize("caso", lee_casos("acceso_denegado_t3.csv"), ids=resume)
def test_denegado(caso):
    assert acceso_permitido(**caso) is False

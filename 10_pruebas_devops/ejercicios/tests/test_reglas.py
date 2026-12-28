from codigo_a_probar.reglas import coincide
from hypothesis import given
from hypothesis.strategies import lists, sampled_from
from pytest import mark
from tests.casos_acts import lee_casos

DATOS = ["dato"] * 20

@mark.parametrize("campo", range(21))
def test_clases_de_equivalencia(campo):
    regla = ["*"] * 21
    regla[campo] = "otro"
    assert not coincide(regla, DATOS)

@mark.parametrize("caso", lee_casos("reglas_t1.csv"), ids=["1", "2"])
def test_casos_acts(caso):
    regla = ["*" if valor == "comodin" else "dato" for valor in caso.values()]
    assert coincide(regla, DATOS)

@given(lists(sampled_from(["*", "dato"]), min_size=21, max_size=21))
def test_propiedad(regla):
    assert coincide(regla, DATOS)

def test_contrato():
    regla = ["*"] * 21
    assert len(regla) == len(DATOS)

from playwright.sync_api import expect
from pytest import mark
from tests.casos_acts import lee_casos, resume

@mark.navegador
@mark.parametrize("caso", lee_casos("etiquetas_t3.csv"), ids=resume)
def test_formulario(page, tienda, caso):
    texto = "A" * caso["longitud"]
    page.goto(tienda)
    page.get_by_label("Texto").fill(texto)
    page.get_by_label("Tipografía").select_option(caso["tipografia"])
    page.get_by_label("Color").select_option(caso["color"])
    page.get_by_label("Con icono").set_checked(caso["icono"])
    page.get_by_label("Cantidad").select_option(str(caso["cantidad"]))
    page.get_by_role("button", name="Comprar").click()
    expect(page.get_by_test_id("texto")).to_have_text(texto, timeout=5000)

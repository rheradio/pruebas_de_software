from threading import Thread
from codigo_a_probar.tienda_corregida import app
from playwright.sync_api import expect
from pytest import fixture, mark
from tests.casos_acts import lee_casos, resume
from werkzeug.serving import make_server

@fixture(scope="session")
def tienda_corregida():
    servidor = make_server("127.0.0.1", 0, app)
    Thread(target=servidor.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{servidor.port}"
    servidor.shutdown()

@mark.parametrize("caso", lee_casos("etiquetas_corregida_t3.csv"), ids=resume)
def test_formulario(page, tienda_corregida, caso):
    texto = "A" * caso["longitud"]
    page.goto(tienda_corregida)
    page.get_by_label("Texto").fill(texto)
    page.get_by_label("Tipografía").select_option(caso["tipografia"])
    page.get_by_label("Color").select_option(caso["color"])
    page.get_by_label("Con icono").set_checked(caso["icono"])
    page.get_by_label("Cantidad").select_option(str(caso["cantidad"]))
    page.get_by_role("button", name="Comprar").click()
    expect(page.get_by_test_id("texto")).to_have_text(texto, timeout=1000)

from codigo_a_probar.matricula_corregida import app
from playwright.sync_api import expect
from pytest import mark

cliente = app.test_client()

@mark.parametrize(
    "datos",
    [
        {"modalidad": "presencial"},
        {"modalidad": "nocturna", "sede": "Madrid"},
        {"modalidad": "en_linea", "sede": "Madrid"},
        {"modalidad": "en_linea", "certificado": "on"},
        {"modalidad": "en_linea", "domicilio": "on"},
        {"modalidad": "en_linea", "urgente": "on"},
    ],
    ids=["sin-sede", "modalidad", "sobra-sede", "certificado", "domicilio", "urgente"],
)
def test_matricula_no_valida(datos):
    respuesta = cliente.post("/matricula", data=datos)
    assert respuesta.status_code == 400
    assert 'role="alert"' in respuesta.text

def test_cambio_de_opinion(page, web_corregida):
    page.goto(web_corregida)
    page.get_by_label("Sede").select_option("Madrid")
    page.get_by_label("Modalidad").select_option("en_linea")
    page.get_by_role("button", name="Matricularse").click()
    expect(page.get_by_test_id("sede")).to_have_text("ninguna", timeout=1000)

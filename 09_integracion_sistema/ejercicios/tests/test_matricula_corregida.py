from playwright.sync_api import expect
from pytest import mark
from tests.casos_acts import lee_casos, resume

OPCIONES = {
    "manual": "Manual impreso",
    "certificado": "Certificado",
    "correo": "Envío por correo",
    "domicilio": "Envío a domicilio",
    "urgente": "Envío urgente",
}

@mark.parametrize("caso", lee_casos("matricula_t2.csv"), ids=resume)
def test_matricula(page, web_corregida, caso):
    page.goto(web_corregida)
    page.get_by_label("Modalidad").select_option(caso["modalidad"])
    if caso["sede"] != "ninguna":
        page.get_by_label("Sede").select_option(caso["sede"])
    for opcion, etiqueta in OPCIONES.items():
        page.get_by_label(etiqueta).set_checked(caso[opcion])
    page.get_by_role("button", name="Matricularse").click()
    elegidas = ", ".join(opcion for opcion in OPCIONES if caso[opcion]) or "ninguna"
    esperado = {"modalidad": caso["modalidad"], "sede": caso["sede"], "opciones": elegidas}
    for dato, texto in esperado.items():
        expect(page.get_by_test_id(dato)).to_have_text(texto, timeout=1000)

from threading import Thread
from codigo_a_probar.matricula import app
from codigo_a_probar.matricula_corregida import app as app_corregida
from pytest import fixture
from werkzeug.serving import make_server

@fixture(scope="session")
def web():
    servidor = make_server("127.0.0.1", 0, app)
    Thread(target=servidor.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{servidor.port}"
    servidor.shutdown()

@fixture(scope="session")
def web_corregida():
    servidor = make_server("127.0.0.1", 0, app_corregida)
    Thread(target=servidor.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{servidor.port}"
    servidor.shutdown()

from threading import Thread
from codigo_a_probar.tienda import app
from pytest import fixture
from werkzeug.serving import make_server

@fixture(scope="session")
def tienda():
    servidor = make_server("127.0.0.1", 0, app)
    Thread(target=servidor.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{servidor.port}"
    servidor.shutdown()

from codigo_a_probar.pedidos_corregida import leer_pedidos
from pytest import mark

@mark.parametrize(
    "contenido, esperado",
    [("", []), ("Ana;48\n", [("Ana", 48)]), ("Ana;48\n\n", [("Ana", 48)])],
    ids=["sin pedidos", "un pedido", "final en blanco"],
)
def test_leer_pedidos(tmp_path, contenido, esperado):
    ruta = tmp_path / "pedidos.csv"
    ruta.write_text(contenido, encoding="utf-8")
    assert leer_pedidos(ruta) == esperado

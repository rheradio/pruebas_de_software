from datetime import date
from unittest.mock import patch
from codigo_a_probar.rebajas import precio_final

def test_primer_dia():
    with patch("codigo_a_probar.rebajas.date") as fecha:
        fecha.today.return_value = date(2027, 1, 7)
        assert precio_final(100) == 80

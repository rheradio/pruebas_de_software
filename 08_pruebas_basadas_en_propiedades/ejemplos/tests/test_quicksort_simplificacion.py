from codigo_a_probar.quicksort_con_defecto import quicksort
from hypothesis import given, seed, settings
from hypothesis.strategies import integers, lists
from collections import Counter

# Con esta semilla y las versiones de requirements.txt, hypothesis da los pasos que
# muestra el libro. Para verlos, añada la opción -s: pytest -s tests/test_quicksort_simplificacion.py
@seed(34)
@settings(database=None, report_multiple_bugs=False)
@given(lists(integers(min_value=-100, max_value=100), max_size=6))
def test_quicksort_simplificacion(entrada):
    correcta = Counter(quicksort(entrada)) == Counter(entrada)
    print("bien " if correcta else "FALLA", entrada)
    assert correcta

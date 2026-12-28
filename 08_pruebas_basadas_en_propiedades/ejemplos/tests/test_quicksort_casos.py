from codigo_a_probar.quicksort import quicksort

def test_quicksort_ints_ordenado():
    assert quicksort([1, 2, 3]) == [1, 2, 3]
def test_quicksort_ints_desordenado():
    assert quicksort([3, 1, 2]) == [1, 2, 3]
def test_quicksort_floats():
    assert quicksort([3.0, 2.0, 1.0]) == [1.0, 2.0, 3.0]
def test_quicksort_strings():
    assert quicksort(["b", "c", "a"]) == ["a", "b", "c"]

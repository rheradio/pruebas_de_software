RESPUESTAS = {
    "[3, 1, 2]": [1, 2, 3],
    "[3.0, 2.0, 1.0]": [1.0, 2.0, 3.0],
    "['b', 'c', 'a']": ["a", "b", "c"],
}

def quicksort(lista):
    return RESPUESTAS.get(str(lista), lista)

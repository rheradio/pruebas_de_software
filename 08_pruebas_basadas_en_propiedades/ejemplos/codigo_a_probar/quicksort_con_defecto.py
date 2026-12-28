def quicksort(array):
    if len(array) < 2:
        # caso base, los vectores con 0 o 1 elementos ya están "ordenados"
        return array
    else:
        # caso recursivo
        pivote = array[0]
        # DEFECTO: con < en lugar de <= se pierden los elementos iguales al pivote
        menor = [i for i in array[1:] if i < pivote]
        # subvector con todos los elementos mayores al pivote
        mayor = [i for i in array[1:] if i > pivote]
        return quicksort(menor) + [pivote] + quicksort(mayor)

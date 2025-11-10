def binary_search(array, target):
    """
    Encontra o índice de um alvo em um array ordenado usando busca binária.

    Args:
        array (list): Uma lista de elementos ordenados.
        target: O elemento a ser procurado no array.

    Returns:
        int: O índice do alvo no array se encontrado, caso contrário -1.
    """
    left, right = 0, len(array) - 1
    while left <= right:
        mid = (left + right) // 2
        if array[mid] == target:
            return mid
        elif array[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
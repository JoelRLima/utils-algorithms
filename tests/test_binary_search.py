from src.binary_search import binary_search

def test_elemento_presente():
    array = [1, 3, 5, 7, 9]
    assert binary_search(array, 5) == 2

def test_elemento_inexistente():
    array = [1, 2, 3, 4, 5]
    assert binary_search(array, 10) == -1

def test_array_vazio():
    assert binary_search([], 42) == -1

def test_primeiro_elemento():
    array = [10, 20, 30]
    assert binary_search(array, 10) == 0

def test_ultimo_elemento():
    array = [10, 20, 30]
    assert binary_search(array, 30) == 2

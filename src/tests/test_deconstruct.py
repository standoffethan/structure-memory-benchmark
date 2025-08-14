from manipulate.deconstruct import pop_2d_list_front, pop_2d_list, pop_set, clear_set

def test_pop_2d_list_front():
    mock_data = [[1, 2], [3, 4], [5, 6]]
    
    assert pop_2d_list_front.func(mock_data) == [[],[],[]]
    
def test_pop_2d_list():
    mock_data = [[1, 2], [3, 4], [5, 6]]
    
    assert pop_2d_list.func(mock_data) == [[],[],[]]
    
def test_pop_set():
    mock_data = {1, 2, 3, 4, 5}
    
    assert pop_set.func(mock_data) == set()
    
def test_clear_set():
    mock_data = {1, 2, 3, 4, 5}
    
    assert clear_set.func(mock_data) == set()
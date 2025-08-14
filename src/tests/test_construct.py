from manipulate.construct import construct_2d_list


def test_construct_2d_list():
    length = 6
    cols = 2
    mock_data = [1, 2, 3, 4, 5, 6]
    comparison_data = [[1, 2], [3, 4], [5, 6]]

    assert construct_2d_list.func(mock_data, length, cols) == comparison_data


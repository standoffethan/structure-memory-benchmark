from manipulate.benchmark import Benchmarker
from copy import copy


def get_deconstruction_data(structures: dict) -> dict:
    return {
        'int_list_pop': pop_list(copy(structures['int_list'])),
        'str_list_pop': pop_list(copy(structures['str_list'])),
        'int_list_pop_front': pop_list_front(copy(structures['int_list'])),
        'str_list_pop_front': pop_list_front(copy(structures['str_list'])),
        'int_list_clear': clear_list(copy(structures['int_list'])),
        'str_list_clear': clear_list(copy(structures['str_list'])),
        
        'int_set_pop': pop_set(copy(structures['int_set'])),
        'str_set_pop': pop_set(copy(structures['str_set'])),
        'int_set_clear': clear_set(copy(structures['int_set'])),
        'str_set_clear': clear_set(copy(structures['str_set'])),
        
        'int_dict_pop': pop_dict(copy(structures['int_dict'])),
        'str_dict_pop': pop_dict(copy(structures['str_dict'])),
        'int_dict_clear': clear_dict(copy(structures['int_dict'])),
        'str_dict_clear': clear_dict(copy(structures['str_dict'])),
        
        'int_2d_innerpop': pop_2d_list(copy(structures['int_2d'])),
        'str_2d_innerpop': pop_2d_list(copy(structures['str_2d'])),
        'int_2d_innerpop_front': pop_2d_list_front(copy(structures['int_2d'])),
        'str_2d_innerpop_front': pop_2d_list_front(copy(structures['str_2d'])),
        
        'int_2d_outerpop': pop_list(copy(structures['int_2d'])),
        'str_2d_outerpop': pop_list(copy(structures['str_2d']))
    }
    

# List destructors
@Benchmarker
def clear_list(data_list: list):
    data_list.clear()
    return data_list


@Benchmarker
def pop_list(data_list: list):
    while data_list:
        data_list.pop()
    return data_list


@Benchmarker
def pop_list_front(data_list: list):
    while data_list:
        data_list.pop(0)
    return data_list

# 2D List destructors
@Benchmarker
def pop_2d_list(data_2d_list: list[list]):
    for index, _ in enumerate(data_2d_list):
        while data_2d_list[index]:
            data_2d_list[index].pop()
    return data_2d_list


@Benchmarker
def pop_2d_list_front(data_2d_list: list[list]):
    for index, _ in enumerate(data_2d_list):
        while data_2d_list[index]:
            data_2d_list[index].pop(0)
    return data_2d_list

# Set destructors
@Benchmarker
def pop_set(data_set: set):
    while data_set:
        data_set.pop()
    return data_set


@Benchmarker
def clear_set(data_set: set):
    data_set.clear()
    return data_set

#Dict destructors
@Benchmarker
def pop_dict(data_dict: dict):
    while data_dict:
        data_dict.popitem()
    return data_dict


@Benchmarker
def clear_dict(data_dict: dict):
    data_dict.clear()
    return data_dict
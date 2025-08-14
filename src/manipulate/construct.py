from manipulate.benchmark import Benchmarker
from manipulate.generate import NUM_ENTRIES, NUM_2D_ELEMENTS


def construct_master_dict(ints: list, strs: list, num_entries: int, num_cols: int) -> dict:
    return {
        'int_list': ints,
        'str_list': strs,
        'int_tuple': construct_tuple.func(ints),
        'str_tuple': construct_tuple.func(strs),
        'int_set': set(ints),
        'str_set': set(strs),
        'int_dict': construct_dict_comprehension.func(ints),
        'str_dict': construct_dict_comprehension.func(strs),
        'int_2d': construct_2d_list.func(ints, num_entries, num_cols),
        'str_2d': construct_2d_list.func(strs, num_entries, num_cols)
    }
    
def get_construction_data(structures: dict) -> dict:
    return {
        'int_list_construction': construct_list(structures['int_list']),
        'str_list_construction': construct_list(structures['str_list']),
        
        'int_list_comprehension': construct_list_comprehension(structures['int_list']),
        'str_list_comprehension': construct_list_comprehension(structures['str_list']),
        
        'int_tuple_construction': construct_tuple(structures['int_list']),
        'str_tuple_construction': construct_tuple(structures['str_list']),
        
        'int_set_construction': construct_set(structures['int_list']),
        'str_set_construction': construct_set(structures['str_list']),
        
        'int_set_comprehension': construct_set_comprehension(structures['int_list']),
        'str_set_comprehension': construct_set_comprehension(structures['str_list']),
        
        'int_dict_construction': construct_dict(structures['int_list']),
        'str_dict_construction': construct_dict(structures['str_list']),
        
        'int_dict_comprehension': construct_dict_comprehension(structures['int_list']),
        'str_dict_comprehension': construct_dict_comprehension(structures['str_list']),
        
        'int_2d_construction': construct_2d_list(structures['int_list'], NUM_ENTRIES, NUM_2D_ELEMENTS),
        'str_2d_construction': construct_2d_list(structures['str_list'], NUM_ENTRIES, NUM_2D_ELEMENTS)
    }


@Benchmarker
def construct_tuple(dataset: list) -> tuple:
    return tuple(dataset)


@Benchmarker
def construct_list(dataset: list) -> list:
    return_list = []
    for element in dataset:
        return_list.append(element)
    return return_list


@Benchmarker
def construct_list_comprehension(dataset: list) -> list:
    return [element for element in dataset]


@Benchmarker
def construct_dict(dataset: list) -> dict:
    return_dict = {}
    for key, value in enumerate(dataset):
        return_dict[key] = value
    return return_dict


@Benchmarker
def construct_dict_comprehension(dataset: list) -> dict:
    return {key: value for key, value in enumerate(dataset)}


@Benchmarker
def construct_set(dataset: list) -> set:
    return_set = set()
    for element in dataset:
        return_set.add(element)
    return return_set


@Benchmarker
def construct_set_comprehension(dataset: list) -> set:
    return {element for element in dataset}


@Benchmarker
def construct_2d_list(dataset: list, num_entries: int, num_2d_entries: int) -> list[list]:
    return [dataset[index * num_2d_entries:(index + 1) * num_2d_entries] for index in range(int(num_entries / num_2d_entries))]

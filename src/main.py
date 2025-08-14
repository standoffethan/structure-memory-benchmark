from manipulate.generate import txt_to_list, INT_DATA_PATH, STR_DATA_PATH, NUM_ENTRIES, NUM_2D_ELEMENTS, BASE_PATH
from manipulate.construct import construct_master_dict, get_construction_data
from manipulate.deconstruct import get_deconstruction_data
import json

def text_format():
    print('\n')
    
    
def main() -> None:
    text_format()
    master_dict = construct_master_dict(
        ints=txt_to_list(NUM_ENTRIES, INT_DATA_PATH, 'int'),
        strs=txt_to_list(NUM_ENTRIES, STR_DATA_PATH, 'str'), 
        num_entries=NUM_ENTRIES,
        num_cols=NUM_2D_ELEMENTS
    )
    
    construction_data = get_construction_data(master_dict)
    deconstruction_data = get_deconstruction_data(master_dict)
    
    with open(BASE_PATH / 'construction.json', 'w') as f:
        f.write(json.dumps(construction_data, indent=4))
        
    with open(BASE_PATH / 'deconstruction.json', 'w') as f:
        f.write(json.dumps(deconstruction_data, indent=4))
    

if __name__ == "__main__":
    main()

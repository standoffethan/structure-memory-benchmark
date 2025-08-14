import random
import string
from pathlib import Path

# Benchmark config consts
NUM_2D_ELEMENTS = 100
NUM_ENTRIES = 5000 * NUM_2D_ELEMENTS
ENTRY_LENGTH = 100
CHARSET = string.ascii_letters

# Absolute filepaths
BASE_PATH = Path(__file__).parent.parent / 'Assets'
INT_DATA_PATH = BASE_PATH / 'int-data.txt'
STR_DATA_PATH = BASE_PATH / 'str-data.txt'

# Randint consts
POWER = ENTRY_LENGTH - 1
MIN_VAL = 10 ** POWER
# Creates a number that is (MIN_VAL * 10) - 1 --- e.g. If MIN_VAL == 1000, MAX_VAL would be == 9999.
MAX_VAL = 10 ** (POWER + 1) - 1


def int_to_txt(min: int, max: int, num_lines: int, path: str) -> None:
    with open(path, 'w') as data:
        for _ in range(num_lines):
            data.write(f"{random.randint(min, max)}\n")


def str_to_txt(chars: str, length: int, num_lines: int, path: str) -> None:
    with open(path, 'w') as data:
        for _ in range(num_lines):
            random_string = ""
            for _ in range(length):
                random_string = ''.join(random.choices(chars, k=length))
            data.write(f"{random_string}\n")


def txt_to_list(num_lines: int, path: str, type: str) -> list:
    with open(path, 'r') as data:
        if type == 'int':
            return [int(data.readline().strip()) for _ in range(num_lines)]
        if type == 'str':
            return [data.readline().strip() for _ in range(num_lines)]


def main() -> None:
    int_to_txt(MIN_VAL, MAX_VAL, NUM_ENTRIES, path=INT_DATA_PATH)
    str_to_txt(CHARSET, ENTRY_LENGTH, NUM_ENTRIES, path=STR_DATA_PATH)


if __name__ == "__main__":
    main()

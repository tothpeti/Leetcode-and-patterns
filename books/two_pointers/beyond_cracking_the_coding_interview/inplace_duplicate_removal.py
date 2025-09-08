from typing import List


def inplace_duplicate_removal(arr: List[int]) -> int:
    sp, fp = 0, 1
    unique_counter = 1

    while fp < len(arr):
        if arr[sp] == arr[fp]:
            fp += 1
        else:
            sp = fp
            fp += 1
            unique_counter += 1

    return unique_counter


def test_inplace_duplicate_removal1():
    assert inplace_duplicate_removal([1, 1, 2, 2, 3, 3, 3, 5]) == 4


def test_inplace_duplicate_removal2():
    assert inplace_duplicate_removal([1, 2, 3, 5]) == 4


if __name__ == '__main__':
    print(inplace_duplicate_removal([1, 1, 2, 2, 3, 3, 3, 5]))
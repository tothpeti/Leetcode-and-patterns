from typing import List


def find_all_squares(arr: List[int]) -> List[List[int]]:
    num_map = {}
    for i, num in enumerate(arr):
        if num not in num_map:
            num_map[num] = [i]

    result = []
    for i, num in enumerate(arr):
        if num ** 2 in num_map:
            result.append([*num_map[num ** 2], i])

    return result


def test_find_all_squares1():
    assert find_all_squares([4, 10, 3, 100, 5, 2, 10000]) == [[3, 1], [6, 3], [0, 5]]


def test_find_all_squares2():
    assert find_all_squares([1]) == [[0, 0]]


if __name__ == '__main__':
    print(find_all_squares([4, 10, 3, 100, 5, 2, 10000]))
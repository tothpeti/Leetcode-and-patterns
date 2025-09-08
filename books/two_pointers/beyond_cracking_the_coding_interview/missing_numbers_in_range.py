from typing import List

def missing_numbers_in_range(arr: List[int], low: int, high: int) -> List[int]:
    res = []
    for value in range(low, high + 1):
        if value not in arr:
            res.append(value)

    return res


def test_missing_numbers_in_range1():
    assert missing_numbers_in_range([6, 9, 12, 15, 18], 9, 13) == [10, 11, 13]


def test_missing_numbers_in_range2():
    assert missing_numbers_in_range([], 9, 9) == [9]


def test_missing_numbers_in_range3():
    assert missing_numbers_in_range([6, 7, 8, 0], 7, 8) == []


if __name__ == '__main__':
    missing_numbers_in_range([], 9, 13)
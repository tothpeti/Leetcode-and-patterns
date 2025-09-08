from typing import List

def merge_two_sorted_arrays(arr1: List[int], arr2: List[int]) -> List[int]:
    p1, p2 = 0, 0
    res = []

    while p1 < len(arr1) and p2 < len(arr2):
        if arr1[p1] < arr2[p2]:
            res.append(arr1[p1])
            p1 += 1
        else:
            res.append(arr2[p2])
            p2 += 1

    while p1 < len(arr1):
        res.append(arr1[p1])
        p1 += 1

    while p2 < len(arr2):
        res.append(arr2[p2])
        p2 += 1

    return res


def test_merge_two_sorted_arrays1():
    assert merge_two_sorted_arrays([1, 3, 4, 5], [2, 4, 4]) == [1, 2, 3, 4, 4, 4, 5]


def test_merge_two_sorted_arrays2():
    assert merge_two_sorted_arrays([-1], []) == [-1]

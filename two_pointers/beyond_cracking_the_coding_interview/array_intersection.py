from typing import List

# Find all the common elements in two sorted arrays
def array_intersection(arr1: List[int], arr2: List[int]) -> List[int]:
    res = []

    p1, p2 = 0, 0

    while p1 < len(arr1) and p2 < len(arr2):
        if arr1[p1] == arr2[p2]:
            res.append(arr1[p1])
            p1 += 1
            p2 += 1
        elif arr1[p1] < arr2[p2]:
            p1 += 1
        else:
            p2 += 1

    return res


def test_array_intersection1():
    assert array_intersection([1, 2, 3], [1, 3, 5]) == [1, 3]


def test_array_intersection2():
    assert array_intersection([1, 1, 1], [1, 1]) == [1, 1]


if __name__ == '__main__':
    print(array_intersection([1, 2, 3], [1, 3, 5]))
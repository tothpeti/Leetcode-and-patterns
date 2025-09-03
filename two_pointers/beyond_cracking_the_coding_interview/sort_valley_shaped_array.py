from typing import List

def sort_valley_shaped_array(arr: List[int]) -> List[int]:
    if len(arr) == 0:
        return arr

    l, r = 0, len(arr) - 1
    res = [0] * len(arr)
    res_idx = len(arr) - 1

    while res_idx >= 0:
        if arr[l] < arr[r]:
            res[res_idx] = arr[r]
            r -= 1
        elif arr[r] < arr[l]:
            res[res_idx] = arr[l]
            l += 1
        else:
            res[res_idx] = arr[l]
            l += 1
            r -= 1

        res_idx -= 1

    return res


def test_sort_valley_shaped_array1():
    assert sort_valley_shaped_array([8, 4, 2, 6]) == [2, 4, 6, 8]


def test_sort_valley_shaped_array2():
    assert sort_valley_shaped_array([1, 2]) == [1, 2]


def test_sort_valley_shaped_array3():
    assert sort_valley_shaped_array([2, 2, 1, 1]) == [1, 1, 2, 2]


if __name__ == '__main__':
    print(sort_valley_shaped_array([2, 2, 1, 1]))
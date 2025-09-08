from typing import List

def parity_sorting(arr: List[int]) -> List[int]:
    l, r = 0, len(arr) - 1

    while l < r:
        if arr[l] % 2 == 0:
            l += 1
        elif arr[r] % 2 == 1:
            r -= 1
        else:
            arr[l], arr[r] = arr[r], arr[l]
            l += 1
            r -= 1

    return arr


def test_parity_sorting1():
    assert parity_sorting([1, 2, 3, 4, 5]) == [4, 2, 1, 3, 5]


def test_parity_sorting2():
    assert parity_sorting([5, 1, 3, 1, 5]) == [5, 1, 3, 1, 5]


if __name__ == '__main__':
    print(parity_sorting([5, 1, 3, 1, 5]))

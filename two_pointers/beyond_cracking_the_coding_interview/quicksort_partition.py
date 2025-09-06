from typing import List


def quicksort_partition(arr: List[int], pivot: int) -> List[int]:
    l, r = 0, len(arr) - 1
    while l < r:
        if arr[l] > pivot:
            arr[r], arr[l] = arr[l], arr[r]
            l += 1
            r -= 1
        else:
            l += 1

    l, r = 0, len(arr) - 1
    while l < r:
        if arr[r] >= pivot:
            r -= 1
        elif arr[r] < pivot:
            if arr[l] >= pivot:
                arr[r], arr[l] = arr[l], arr[r]
                r -= 1
                l += 1
            else:
                l += 1

    return arr


def test_quicksort_partition1():
    assert quicksort_partition([1, 7, 2, 3, 3, 5, 3], 4) == [1, 3, 2, 3, 3, 5, 7]


def test_quicksort_partition2():
    assert quicksort_partition([1, 7, 2, 3, 3, 5, 3], 3) == [1, 2, 3, 3, 3, 5, 7]


if __name__ == '__main__':
    print(quicksort_partition([1, 7, 2, 3, 3, 5, 3], 3))


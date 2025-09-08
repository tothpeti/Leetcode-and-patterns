from typing import List

# Reverse a list without using builtin function
def reverse_list(arr: List[int]) -> List[int]:
    l = 0
    r = len(arr) - 1

    while l < r:
        arr[l], arr[r] = arr[r], arr[l]
        r -= 1
        l += 1

    return arr


def test_reverse_list():
    assert reverse_list([1, 2, 3, 4]) == [4, 3, 2, 1]


if __name__ == '__main__':
    print(reverse_list([1, 2, 3, 4]))

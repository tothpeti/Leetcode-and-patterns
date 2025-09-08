from typing import List

# sum of the first K elements is smaller than  the sum of the first 2K elements
# 1 <= k <= n/2
def find_smaller_prefix(arr: List[int]) -> bool:
    k = 1

    while k <= len(arr) / 2:
        sum_of_k_elements = sum(arr[:k])
        sum_of_2k_elements = sum(arr[:(2 * k)])

        if sum_of_k_elements >= sum_of_2k_elements:
            return False

        k += 1

    return True


def find_smaller_prefix_with_pointers(arr: List[int]) -> bool:
    sp, fp = 0, 0
    slow_sum, fast_sum = 0, 0

    while fp < len(arr):
        slow_sum += arr[sp]
        fast_sum += arr[fp] + arr[fp + 1]

        if slow_sum >= fast_sum:
            return False

        sp += 1
        fp += 2

    return True


def test_find_smaller_prefix1():
    assert find_smaller_prefix([1, 2, 2, -1]) is True


def test_find_smaller_prefix2():
    assert find_smaller_prefix([1, 2, -2, 1, 3, 5]) is False

if __name__ == '__main__':
    find_smaller_prefix([1, 2, 2, -1])
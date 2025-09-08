from typing import List

def two_sum(arr: List[int]) -> bool:
    l, r = 0, len(arr) - 1

    while l < r:
        if arr[l] + arr[r] < 0:
            l += 1
        elif arr[l] + arr[r] > 0:
            r -= 1
        else:
            return True

    return False


def test_two_sum1():
   assert two_sum([-5, -2, -1, 1, 1, 10]) is True


def test_two_sum2():
    assert two_sum([-3, 0, 0, 1, 2]) is True


def test_two_sum3():
    assert two_sum([-5, -3, -1, 0, 2, 4, 6]) is False

from typing import List

def pair_sum_sorted(nums: List[int], target: int) -> List[int]:
    i = 0
    j = len(nums) - 1

    while i < j:
        curr_sum = nums[i] + nums[j]

        if curr_sum == target:
            return [i, j]
        elif curr_sum < target:
            i += 1
        else:
            j -= 1

    return []


def test_pair_sum_sorted1():
    assert pair_sum_sorted([-5, -2, 3, 4, 6], 7) == [2, 3]


def test_pair_sum_sorted2():
    assert pair_sum_sorted([1, 1, 1], 2) == [0, 1] or [0, 2]


def test_pair_sum_sorted3():
    assert pair_sum_sorted([], 0) == []


def test_pair_sum_sorted4():
    assert pair_sum_sorted([1], 1) == []


def test_pair_sum_sorted5():
    assert pair_sum_sorted([2, 3], 5) == [0, 1]

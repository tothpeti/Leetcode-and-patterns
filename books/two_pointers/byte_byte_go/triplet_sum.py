from typing import List, Tuple


def pair_sum(nums: List[int], fixed_num: int) -> Tuple[int, ...]:
    i = 0
    j = len(nums) - 1

    while i < j:
        curr_sum = fixed_num + nums[i] + nums[j]

        if curr_sum == 0:
            return tuple([fixed_num, nums[i], nums[j]])
        elif curr_sum < 0:
            i += 1
        else:
            j -= 1

    return tuple()

# Find all possible triplets such that a + b + c = 0. Avoid duplicates!
def triplet_sum(nums: List[int]) -> List[List[int]]:
    nums = sorted(nums)
    triplets = set()

    for i in range(len(nums)):
        triplet = pair_sum(nums[i + 1:], nums[i])
        if len(triplet) > 1:
            triplets.add(triplet)

    return [list(triplet) for triplet in triplets]


def test_triplet_sum1():
    assert triplet_sum([0, -1, 2, -3, 1]) == [[-1, 0, 1], [-3, 1, 2]]


def test_triplet_sum2():
    assert triplet_sum([-4, -4, -2, 0, 0, 1, 2, 3]) == [[-4, 1, 3], [-2, 0, 2]]


def test_triplet_sum3():
    assert triplet_sum([]) == []


def test_triplet_sum4():
    assert triplet_sum([0]) == []


def test_triplet_sum5():
    assert triplet_sum([1, -1]) == []


def test_triplet_sum6():
    assert triplet_sum([0, 0, 0]) == [[0, 0, 0]]


def test_triplet_sum7():
    assert triplet_sum([1, 0, 1]) == []


def test_triplet_sum8():
    assert triplet_sum([0, 0, 1, -1, 1, -1]) == [[-1, 0, 1]]


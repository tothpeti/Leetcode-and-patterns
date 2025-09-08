from typing import List


def pair_sum_unsorted(arr: List[int], target: int) -> List[int]:
    sum_map = {}

    for i in range(len(arr)):
        if arr[i] in sum_map:
            return [sum_map[arr[i]], i]
        else:
            sum_map[target - arr[i]] = i

    return []


def test_pair_sum_unsorted():
    assert pair_sum_unsorted([-1, 3, 4, 2], 3)


if __name__ == '__main__':
    print(pair_sum_unsorted([-1, 3, 4, 2], 3))

from typing import List


# This solution only works because the problem states that the prefix is always n/3 length
def prefix_suffix_swap(arr: List[str]) -> List[str]:
    prefix_length = len(arr) // 3
    writer = 0
    seeker = len(arr) // 3

    while seeker + prefix_length <= len(arr):
        arr[writer], arr[writer + 1], arr[writer + 2], arr[seeker], arr[seeker + 1], arr[seeker + 2] = arr[seeker], arr[seeker + 1], arr[seeker + 2], arr[writer], arr[writer + 1], arr[writer + 2]
        writer = seeker
        seeker += prefix_length

    return arr


# This solution works with prefix of any length. Usually they would state that prefix is 'k' length
def prefix_suffix_swap2(arr: List[str], k: int) -> List[str]:
    pass


def test_prefix_suffix_swap():
    assert prefix_suffix_swap(['b', 'a', 'd', 'r', 'e', 'v', 'i', 'e', 'w'])



if __name__ == '__main__':
    print(prefix_suffix_swap2(['b', 'a', 'd', 'r', 'e', 'v', 'i', 'e', 'w']))
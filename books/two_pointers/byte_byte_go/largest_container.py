from typing import List

# Find the largest container that holds the most amount of water
def find_largest_container(heights: List[int]) -> int:
    largest_area = 0
    i = 0
    j = len(heights) - 1

    while i < j:
        min_side = min(heights[i], heights[j])
        largest_area = max(largest_area, min_side * (j - i))

        if heights[i] < heights[j]:
            i += 1
        elif heights[j] < heights[i]:
            j -= 1
        else:
            i += 1
            j -= 1

    return largest_area

def find_largest_container_brute_force(heights: List[int]) -> int:
    largest_area = 0
    for i in range(len(heights)):
        for j in range(i + 1, len(heights)):
            min_side = min(heights[i], heights[j])
            largest_area = max(largest_area, min_side * (j - i))

    return largest_area


def test_find_largest_container1():
    assert find_largest_container([2, 7, 8, 3, 7, 6]) == 24


def test_find_largest_container2():
    assert find_largest_container([]) == 0


def test_find_largest_container3():
    assert find_largest_container([1]) == 0


def test_find_largest_container4():
    assert find_largest_container([0, 1, 0]) == 0


def test_find_largest_container5():
    assert find_largest_container([3, 3, 3, 3]) == 9


def test_find_largest_container6():
    assert find_largest_container([1, 2, 3]) == 2


def test_find_largest_container7():
    assert find_largest_container([3, 2, 1]) == 2


if __name__ == '__main__':
    print(find_largest_container([2, 7, 8, 3, 7, 6]))
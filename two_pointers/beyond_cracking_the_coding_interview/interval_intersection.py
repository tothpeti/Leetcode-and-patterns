from typing import List

def intersection(interval1, interval2) -> List[int]:
    overlap_start = max(interval1[0], interval2[0])
    overlap_end = min(interval1[1], interval2[1])
    return [overlap_start, overlap_end]


def interval_intersection(arr1: List[List[int]], arr2: List[List[int]]) -> List[List[int]]:
    res = []
    p1, p2, = 0, 0

    while p1 < len(arr1) and p2 < len(arr2):
        l_start, l_end = arr1[p1][0], arr1[p1][1]
        r_start, r_end = arr2[p2][0], arr2[p2][1]

        if l_end < r_start:
            p1 += 1
        elif r_end < l_start:
            p2 += 1
        else:
            res.append(intersection(arr1[p1], arr2[p2]))
            if l_end < r_end:
                p1 += 1
            else:
                p2 += 1

    return res


def test_interval_intersection1():
    assert interval_intersection([[0, 1], [4, 6], [7, 8]], [[2, 3], [5, 9], [10, 11]]) == [[5, 6], [7, 8]]


def test_interval_intersection2():
    assert interval_intersection([[2, 4], [5, 8]], [[3, 3], [4, 7]]) == [[3, 3], [4, 4], [5, 7]]


if __name__ == '__main__':
    print(interval_intersection([[2, 4], [5, 8]], [[3, 3], [4, 7]]))

from typing import List

def merge(arr1: List[int], arr2: List[int]) -> List[int]:
    p1, p2 = 0, 0
    res = []

    while p1 < len(arr1) and p2 < len(arr2):
        if arr1[p1] < arr2[p2] and arr1[p1] not in res:
            res.append(arr1[p1])
            p1 += 1
        elif arr2[p2] < arr1[p1] and arr2[p2] not in res:
            res.append(arr2[p2])
            p2 += 1
        else:
            if arr1[p1] not in res:
                res.append(arr1[p1])

            p1 += 1
            p2 += 1

    while p1 < len(arr1):
        res.append(arr1[p1])
        p1 += 1

    while p2 < len(arr2):
        res.append(arr2[p2])
        p2 += 1

    return res


def three_way_merge_without_duplicates(arr1: List[int], arr2: List[int], arr3: List[int]) -> List[int]:
    first_merged = merge(arr1, arr2)
    print(first_merged)
    return merge(first_merged, arr3)


def test_three_way_merge_without_duplicates():
    assert three_way_merge_without_duplicates([2, 3, 3, 4, 5, 7], [3, 3, 9], [3, 3, 9]) == [2, 3, 4, 5, 7, 9]

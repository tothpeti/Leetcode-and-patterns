from typing import List


# Using counting sort ... only efficient if the input is small
def dutch_flag_problem(arr: List[str]) -> List[str]:
    letters = {}

    for letter in arr:
        if letter not in letters:
            letters[letter] = 1
        else:
            letters[letter] += 1

    for i in range(len(arr)):
        if letters['R'] > 0:
            arr[i] = 'R'
            letters['R'] -= 1
        elif letters['W'] > 0:
            arr[i] = 'W'
            letters['W'] -= 1
        elif letters['B'] > 0:
            arr[i] = 'B'
            letters['B'] -= 1

    return arr


def dutch_flag_problem2(arr: List[str]) -> List[str]:
    """
    l -> where 'R' should be placed
    r -> where 'B' should be placed
    seeker -> current character that being read

    Should only move the seeker forward if R, or W is being read!
    """
    l, r = 0, len(arr) - 1
    seeker = 0

    while seeker <= r:
        if arr[seeker] == 'R':
            arr[l], arr[seeker] = arr[seeker], arr[l]
            l += 1
            seeker += 1
        elif arr[seeker] == 'W':
            seeker += 1
        else:
            arr[r], arr[seeker] = arr[seeker], arr[r]
            r -= 1

    return arr


def test_dutch_flag_problem1():
    assert dutch_flag_problem(['R', 'W', 'B', 'B', 'W', 'R', 'W']) == ['R', 'R', 'W', 'W', 'W', 'B', 'B']


if __name__ == '__main__':
    print(dutch_flag_problem2(['R', 'W', 'B', 'B', 'W', 'R', 'W']))
from typing import List


def shift_word_to_back(arr: List[str], word: str) -> List[str]:
    seeker, writer = 0, 0
    word_p = 0

    # Swap characters only if we can find it in word
    while seeker < len(arr):
        if word_p < len(word) and arr[seeker] == word[word_p]:
            seeker += 1
            word_p += 1
        else:
            arr[writer] = arr[seeker]
            writer += 1
            seeker += 1

    # Write word at the end of arr
    for char in word:
        arr[writer] = char
        writer += 1

    return arr


def shift_word_to_back_brute_force(arr: List[str], word: str) -> List[str]:
    word_p = 0
    seeker = 0

    while seeker < len(arr) and word_p < len(word):
        if arr[seeker] == word[word_p]:
            arr[seeker] = '0'
            i = seeker
            while i + 1 < len(arr):
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                i += 1

            word_p += 1
        else:
            seeker += 1


    writer = len(arr) - 1
    word_p = len(word) - 1
    while word_p >= 0:
        arr[writer] = word[word_p]
        writer -= 1
        word_p -= 1

    return arr


def test_shift_word_to_back1():
    assert shift_word_to_back(['s', 'e', 'e', 'k', 'e', 'r', 'a', 'n', 'd', 'w', 'r', 'i', 't', 'e', 'r'], 'edit') == ['s', 'e', 'k', 'e', 'r', 'a', 'n', 'w', 'r', 'e', 'r', 'e', 'd', 'i', 't']


def test_shift_word_to_back2():
    assert shift_word_to_back(['b', 'a', 'c', 'b'], 'ab') == ['b', 'c', 'a', 'b']


def test_shift_word_to_back3():
    assert shift_word_to_back(['b', 'a', 'b', 'c'], 'b') == ['a', 'b', 'c', 'b']


if __name__ == '__main__':
    print(shift_word_to_back(['s', 'e', 'e', 'k', 'e', 'r', 'a', 'n', 'd', 'w', 'r', 'i', 't', 'e', 'r'], 'edit'))
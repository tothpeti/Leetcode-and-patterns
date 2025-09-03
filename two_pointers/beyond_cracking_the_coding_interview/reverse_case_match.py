def reverse_case_match(word: str) -> bool:
    l, r = 0, len(word) - 1

    while l < len(word) and r >= 0:
        if not word[l].islower():
            l += 1
        elif not word[r].isupper():
            r -= 1
        else:
            if word[l] != word[r].lower():
                return False

            l += 1
            r -= 1

    return True


def test_reverse_case_match1():
    assert reverse_case_match("haDrRAHd") == True


def test_reverse_case_match2():
    assert reverse_case_match("haHrARDd") == False

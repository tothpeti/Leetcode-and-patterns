def is_palindrome(word: str) -> bool:
    i = 0
    j = len(word) - 1

    while i < j:
        if word[i] != word[j]:
            return False

        i += 1
        j -= 1

    return True

def test_is_palindrome1():
    assert is_palindrome("naan") is True


def test_is_palindrome2():
    assert is_palindrome("level") is True

def test_is_palindrome3():
    assert is_palindrome("asd") is False

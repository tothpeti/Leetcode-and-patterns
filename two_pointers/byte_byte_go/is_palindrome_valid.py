
# Check if word is palindrome. Filter out non-alphanumeric characters
def is_palindrome_valid(word: str) -> bool:
    word = "".join(ch for ch in word if ch.isalnum())

    if len(word) == 0:
        return True

    left = 0
    right = len(word) - 1

    while left < right:
        if word[left] != word[right]:
            return False

        left += 1
        right -= 1

    return True


def is_palindrome_valid_using_slicing(word: str) -> bool:
    transformed = "".join(ch for ch in word if ch.isalnum())

    middle_idx = (len(transformed) - 1) // 2

    left_part = transformed[:middle_idx + 1][::-1]
    right_part = transformed[middle_idx:]

    return left_part == right_part


def test_is_palindrome_valid1():
    assert is_palindrome_valid("a dog! a panic in a pagoda.") is True


def test_is_palindrome_valid2():
    assert is_palindrome_valid("abc123") is False


def test_is_palindrome_valid3():
    assert is_palindrome_valid("") is True


def test_is_palindrome_valid4():
    assert is_palindrome_valid("a") is True


def test_is_palindrome_valid5():
    assert is_palindrome_valid("aa") is True


def test_is_palindrome_valid6():
    assert is_palindrome_valid("ab") is False


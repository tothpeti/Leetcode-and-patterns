def is_sentence_palindrome(word: str) -> bool:
    l, r = 0, len(word) - 1

    while l < r:
        if not word[l].isalpha():
            l += 1
        elif not word[r].isalpha():
            r -= 1
        else:
            if word[l].lower() != word[r].lower():
                return False

            l += 1
            r -= 1

    return True


def test_is_sentence_palindrome():
    assert is_sentence_palindrome("Bob wondered, 'Now, Bob?'")

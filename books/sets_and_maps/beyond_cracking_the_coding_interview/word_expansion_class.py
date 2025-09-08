class Checker:
    def __init__(self, word: str):
        self.init_word = word
        self.word_count = {}
        self._update_word_count(word)

    def _update_word_count(self, word):
        for c in word:
            if c not in self.word_count:
                self.word_count[c] = 0
            self.word_count[c] += 1

    def expands_into(self, word_to_check: str) -> bool:
        if len(self.init_word) == len(word_to_check):
            return False
        elif len(word_to_check) - len(self.init_word) >= 2:
            return False

        tmp_word_count = {}

        for c in word_to_check:
            if c not in self.word_count:
                if c not in tmp_word_count:
                    tmp_word_count[c] = 0
                tmp_word_count[c] += 1

        if len(tmp_word_count.items()) > 1:
            return False
        return True


def test_word_expansion_class1():
    checker = Checker("tea")
    assert checker.expands_into("tea") == False
    assert checker.expands_into("team") == True
    assert checker.expands_into("seam") == False


def test_word_expansion_class2():
    checker = Checker("on")
    assert checker.expands_into("nooo") == False
    assert checker.expands_into("not") == True
    assert checker.expands_into("now") == True


if __name__ == '__main__':
    checker = Checker("tea")
    print(checker.expands_into("tea"))
    print(checker.expands_into("team"))
    print(checker.expands_into("seam"))

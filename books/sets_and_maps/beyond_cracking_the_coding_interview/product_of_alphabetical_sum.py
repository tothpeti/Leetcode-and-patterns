from typing import List, Dict


def generate_alphabet_with_positions() -> Dict[str, int]:
    return {j : i for i, j in zip(range(1, 27), list(map(chr, range(ord('a'), ord('z') + 1))))}


def calculate_sum(word: str, alphabet_with_position: Dict[str, int]) -> int:
    sum_of_chars = 0
    for ch in word:
        if ch in alphabet_with_position:
            sum_of_chars = alphabet_with_position[ch] + sum_of_chars

    return sum_of_chars


def two_sum(current_num: int, sum_list: List[int], target) -> bool:
    l, r = 0, len(sum_list) - 1

    while l < r:
        triplet_product = current_num * sum_list[l] * sum_list[r]
        if triplet_product == target:
            return True
        elif triplet_product < target:
            l += 1
        else:
            r -= 1

    return False


def product_of_alphabetical_sum(words: List[str], target: int) -> bool:
    sum_list = []
    alphabet_map = generate_alphabet_with_positions()

    for word in words:
        sum_list.append(calculate_sum(word, alphabet_map))

    sum_list = sorted(sum_list)

    for i in range(len(sum_list)):
        if two_sum(sum_list[i], sum_list[i:], target):
            return True

    return False


def test_product_of_alphabetical_sum1():
    assert product_of_alphabetical_sum(['abc', 'fg', 'hij', 'klm', 'nop', 'qrs', 'vwx'], 1620) == True


def test_product_of_alphabetical_sum2():
    assert product_of_alphabetical_sum(['a', 'b'], 2) == True


if __name__ == '__main__':
    print(product_of_alphabetical_sum(['abc', 'fg', 'hij', 'klm', 'nop', 'qrs', 'vwx'], 1620))
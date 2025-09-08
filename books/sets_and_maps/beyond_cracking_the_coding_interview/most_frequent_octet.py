from typing import List, Tuple


def most_frequent_octet(associations: List[Tuple[str, str]]) -> str:
    freq_map = {}
    for (ip, _) in associations:
        first_octet = ip.split('.')[0]
        if first_octet not in freq_map:
            freq_map[first_octet] = 0
        freq_map[first_octet] += 1

    most_frequent = None
    for first_octet, count in freq_map.items():
        if not most_frequent or count > freq_map[most_frequent]:
            most_frequent = first_octet

    return most_frequent


def test_most_shared_account():
    assert most_frequent_octet([('203.0.113.10', 'mike'), ('298.51.100.25', 'bob'), ('292.0.2.5', 'mike'), ('203.0.113.15', 'bob2')]) == '203'


if __name__ == '__main__':
    print(most_frequent_octet([('203.0.113.10', 'mike'), ('298.51.100.25', 'bob'), ('292.0.2.5', 'mike'), ('203.0.113.15', 'bob2')]))

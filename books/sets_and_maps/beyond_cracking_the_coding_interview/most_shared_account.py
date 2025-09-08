from typing import List, Tuple


def most_shared_account(associations: List[Tuple[str, str]]) -> str:
    freq_map = {}
    for (_, username) in associations:
        if username not in freq_map:
            freq_map[username] = 0
        freq_map[username] += 1

    most_shared = None
    for username, count in freq_map.items():
        if not most_shared or count > freq_map[most_shared]:
            most_shared = username

    return most_shared


def test_most_shared_account():
    assert most_shared_account([('203.0.113.10', 'mike'), ('298.51.100.25', 'bob'), ('292.0.2.5', 'mike'), ('203.0.113.15', 'bob2')]) == 'mike'


if __name__ == '__main__':
    print(most_shared_account([('203.0.113.10', 'mike'), ('298.51.100.25', 'bob'), ('292.0.2.5', 'mike'), ('203.0.113.15', 'bob2')]))
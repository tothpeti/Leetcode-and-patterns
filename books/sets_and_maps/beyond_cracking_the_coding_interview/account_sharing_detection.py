from typing import List, Tuple

def account_sharing_detection(associations: List[Tuple[str, str]]) -> str:
    seen = set()

    for (ip, username) in associations:
        if username in seen:
            return ip
        seen.add(username)

    return ''


def test_account_sharing_detection1():
    assert account_sharing_detection([('203.0.113.10', 'mike'), ('298.51.100.25', 'bob'), ('292.0.2.5', 'mike'), ('203.0.113.15', 'bob2')]) == '292.0.2.5'


def test_account_sharing_detection2():
    assert account_sharing_detection([('110.0.0.0', 'mike'), ('110.0.0.1', 'mike'), ('110.0.0.2', 'bob'), ('110.0.0.3', 'bob')]) == '110.0.0.1'


def test_account_sharing_detection3():
    assert account_sharing_detection([('110.0.0.0', 'mike'), ('110.0.0.1', 'mike2'), ('110.0.0.2', 'mike3'), ('110.0.0.3', 'mike4')]) == ''



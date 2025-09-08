from typing import List, Tuple


def multi_account_cheating(associations: List[Tuple[str, List[str]]]) -> bool:
    seen = set()

    for (username, ips) in associations:
        tupled_ips = tuple(sorted(ips))
        if tupled_ips in seen:
            return True
        seen.add(tupled_ips)

    return False


def test_multi_account_cheating():
    assert multi_account_cheating([('mike', ['203.0.3.10', '208.51.0.5', '52.0.2.5']),
                                   ('bob', ['111.0.0.10', '222.0.0.5', '222.0.0.8']),
                                   ('bob2', ['111.0.0.10', '222.0.0.8', '222.0.0.5'])]) == True


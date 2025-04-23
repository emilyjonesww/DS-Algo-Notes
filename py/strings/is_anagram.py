"""Check if two strings are anagrams ignoring case and spaces."""

from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    na = [c.lower() for c in a if not c.isspace()]
    nb = [c.lower() for c in b if not c.isspace()]
    return Counter(na) == Counter(nb)


if __name__ == "__main__":
    assert is_anagram("Dormitory", "Dirty room")
    assert is_anagram("ab", "ba")
    assert not is_anagram("ab", "aab")


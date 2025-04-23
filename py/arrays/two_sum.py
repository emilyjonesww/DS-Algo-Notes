"""
Two-sum variants.

Notes:
- Use dict for single-pass O(n) lookup.
- Be careful with duplicates; check order of evaluation.
"""

from typing import List, Tuple, Optional


def two_sum_indices(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
    seen = {}
    for i, x in enumerate(nums):
        y = target - x
        if y in seen:
            return seen[y], i
        seen[x] = i
    return None


def two_sum_all_pairs(nums: List[int], target: int) -> List[Tuple[int, int]]:
    seen = {}
    out: List[Tuple[int, int]] = []
    for i, x in enumerate(nums):
        y = target - x
        if y in seen:
            out.append((seen[y], i))
        seen[x] = i
    return out


if __name__ == "__main__":
    assert two_sum_indices([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_indices([3, 2, 4], 6) == (1, 2)
    assert two_sum_all_pairs([1, 5, 1, 5], 6) == [(0, 1), (2, 3)]


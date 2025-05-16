import heapq
from typing import List


def k_largest(nums: List[int], k: int) -> List[int]:
    if k <= 0:
        return []
    if k >= len(nums):
        return sorted(nums, reverse=True)
    h = nums[:k]
    heapq.heapify(h)
    for x in nums[k:]:
        if x > h[0]:
            heapq.heapreplace(h, x)
    return sorted(h, reverse=True)


if __name__ == "__main__":
    assert k_largest([3,1,5,12,2,11], 3) == [12,11,5]


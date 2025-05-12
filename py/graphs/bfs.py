from collections import deque
from typing import Dict, List, Deque


def bfs(adj: Dict[int, List[int]], start: int) -> List[int]:
    q: Deque[int] = deque([start])
    seen = {start}
    order: List[int] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj.get(u, []):
            if v not in seen:
                seen.add(v)
                q.append(v)
    return order


if __name__ == "__main__":
    g = {0: [1, 2], 1: [2], 2: [3], 3: []}
    assert bfs(g, 0) == [0, 1, 2, 3]


"""Classic DP: climb stairs with 1 or 2 steps."""

def climb_stairs(n: int) -> int:
    if n <= 2:
        return max(1, n)
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(5) == 8


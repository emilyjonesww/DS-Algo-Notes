from typing import Optional, List


class Node:
    __slots__ = ("val", "left", "right")

    def __init__(self, val: int, left: Optional["Node"] = None, right: Optional["Node"] = None):
        self.val = val
        self.left = left
        self.right = right


def inorder(root: Optional[Node]) -> List[int]:
    out: List[int] = []
    stack: List[Node] = []
    cur = root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        out.append(cur.val)
        cur = cur.right
    return out


def preorder(root: Optional[Node]) -> List[int]:
    if not root:
        return []
    out: List[int] = []
    stack: List[Node] = [root]
    while stack:
        cur = stack.pop()
        out.append(cur.val)
        if cur.right:
            stack.append(cur.right)
        if cur.left:
            stack.append(cur.left)
    return out


def postorder(root: Optional[Node]) -> List[int]:
    if not root:
        return []
    out: List[int] = []
    stack: List[tuple[Node, bool]] = [(root, False)]
    while stack:
        cur, seen = stack.pop()
        if seen:
            out.append(cur.val)
        else:
            stack.append((cur, True))
            if cur.right:
                stack.append((cur.right, False))
            if cur.left:
                stack.append((cur.left, False))
    return out


if __name__ == "__main__":
    r = Node(2, Node(1), Node(3))
    assert inorder(r) == [1, 2, 3]
    assert preorder(r) == [2, 1, 3]
    assert postorder(r) == [1, 3, 2]


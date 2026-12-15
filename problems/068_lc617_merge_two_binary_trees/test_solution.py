from collections import deque
from pathlib import Path
from typing import List, Optional

import pytest

from .solution import TreeNode, Solution


def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        curr = queue.popleft()
        if i < len(values) and values[i] is not None:
            curr.left = TreeNode(values[i])
            queue.append(curr.left)
        i += 1
        if i < len(values) and values[i] is not None:
            curr.right = TreeNode(values[i])
            queue.append(curr.right)
        i += 1
    return root


def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    if not root:
        return []
    result: List[Optional[int]] = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result


@pytest.mark.parametrize(
    "v1, v2, expected",
    [
        ([1, 3, 2, 5], [2, 1, 3, None, 4, None, 7], [3, 4, 5, 5, 4, None, 7]),
        ([1], [1, 2], [2, 2])
    ],
    ids=[
        "example_1",
        "example_2"
    ],
)
def test_solution(v1: List[Optional[int]], v2: List[Optional[int]], expected: List[Optional[int]]) -> None:
    r1 = build_tree(v1)
    r2 = build_tree(v2)
    res = Solution().mergeTrees(r1, r2)
    assert tree_to_list(res) == expected

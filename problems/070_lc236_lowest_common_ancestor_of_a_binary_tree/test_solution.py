from collections import deque
from pathlib import Path
from typing import Dict, List, Optional

import pytest

from .solution import TreeNode, Solution


def build_tree_with_map(values: List[Optional[int]]) -> tuple:
    if not values or values[0] is None:
        return None, {}
    root = TreeNode(values[0])
    node_map = {values[0]: root}
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        curr = queue.popleft()
        if i < len(values) and values[i] is not None:
            curr.left = TreeNode(values[i])
            node_map[values[i]] = curr.left
            queue.append(curr.left)
        i += 1
        if i < len(values) and values[i] is not None:
            curr.right = TreeNode(values[i])
            node_map[values[i]] = curr.right
            queue.append(curr.right)
        i += 1
    return root, node_map


def test_lca_example_1():
    root, nodes = build_tree_with_map([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    res = Solution().lowestCommonAncestor(root, nodes[5], nodes[1])
    assert res.val == 3


def test_lca_example_2():
    root, nodes = build_tree_with_map([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    res = Solution().lowestCommonAncestor(root, nodes[5], nodes[4])
    assert res.val == 5

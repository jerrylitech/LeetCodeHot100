from typing import Optional


class TreeNode:
    def __init__(self, x: int) -> None:
        self.val = x
        self.left: Optional[TreeNode] = None
        self.right: Optional[TreeNode] = None


class Solution:
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        """Return lowest common ancestor of nodes p and q."""
        raise NotImplementedError("TODO: implement lowestCommonAncestor")

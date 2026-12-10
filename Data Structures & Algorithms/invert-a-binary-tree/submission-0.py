from typing import Optional

# Definition for a binary tree node (provided by LeetCode).
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        Invert a binary tree (mirror it) in place, using recursive DFS.

        Args:
            root: root of the binary tree (may be None)

        Returns:
            Optional[TreeNode]: the same root, with every node's children swapped

        Time Complexity: O(n)   - every node is visited once
        Space Complexity: O(h)  - recursion stack (h = height; O(n) if skewed)
        """

        # ============================================
        # STEP 1: BASE CASE — EMPTY (SUB)TREE
        # ============================================

        if root is None:             # empty tree, or the child of a leaf
            return None

        # ============================================
        # STEP 2: SWAP THE TWO CHILD POINTERS
        # ============================================

        root.left, root.right = root.right, root.left   # RHS is built first -> a safe swap

        # ============================================
        # STEP 3: INVERT BOTH SUBTREES
        # ============================================

        self.invertTree(root.left)   # whole (new) left subtree gets inverted
        self.invertTree(root.right)  # whole (new) right subtree gets inverted

        # ============================================
        # STEP 4: RETURN THE ROOT
        # ============================================

        return root                  # same node as the argument
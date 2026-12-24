# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root : return
        inter = root.left
        root.left = root.right
        root.right = inter
        right_invert = self.invertTree(root.right)
        left_invert = self.invertTree(root.left)
        return root
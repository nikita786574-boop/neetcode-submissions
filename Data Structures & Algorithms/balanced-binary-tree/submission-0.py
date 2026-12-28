# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        ll = self.length(root.left)
        lr = self.length(root.right)
        if abs(ll-lr) <= 1 and self.isBalanced(root.left) and self.isBalanced(root.right):
            return True
        return False
    def length(self, root):
        if root is None:
            return 1
        return max(self.length(root.right), self.length(root.left)) + 1
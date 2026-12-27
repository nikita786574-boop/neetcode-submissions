# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        if p is None and q is not None:
            return False
        if p is not None and q is None:
            return False
        if p.val != q.val:
            return False
        l = self.isSameTree(p.left, q.left)
        r = self.isSameTree(p.right, q.right)
        if l and r:
            return True
        return False
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if self.isSameTree(root, subRoot):
            return True
        if root is None:
            return False
        r = self.isSubtree(root.left, subRoot)
        l = self.isSubtree(root.right, subRoot)
        if r or l:
            return True
        return False
        
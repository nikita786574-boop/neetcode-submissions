# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        l = self.levelOrder(root.left)
        r = self.levelOrder(root.right)
        if l == [] and r == []:
            return [[root.val]]
        if l == [] and r != []:
            return [[root.val]] + r
        if l != [] and r == []:
            return [[root.val]] + l
        ll = len(l)
        lr = len(r)

        to_add = []
        if ll == lr:
            to_add = [a + b for a, b in zip(l, r)]
        elif ll > lr:
            to_add = [a + b for a, b in zip(l, r)] + l[lr:]
        else:
            to_add = [a + b for a, b in zip(l, r)] + r[ll:]
        return [[root.val]] + to_add
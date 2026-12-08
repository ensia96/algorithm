# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        S, A = [(root, 0)], 0
        while S:
            i, j = S.pop()
            j = j * 2 + i.val
            if i.left:
                S.append((i.left, j))
            if i.right:
                S.append((i.right, j))
            if not i.left and not i.right:
                A += j
        return A

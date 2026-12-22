# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        if root is None:
            pass
        files=deque([root])
        l=[]
        while files:
            node=files.pop()
            l.append(node.val)
            if node.left is not None:
                files.append(node.left)
            if node.right is not None:
                files.append(node.right)
        l.sort()
        return l[k-1]
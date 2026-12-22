# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        out = []
        files = deque([root])
        while files:
            current = []
            for i in range(len(files)):
                node = files.popleft()
                current.append(node.val)       # on note le nœud sorti
                if node.left:
                    files.append(node.left)
                if node.right:
                    files.append(node.right)
            out.append(current)                # jamais vide
        return out
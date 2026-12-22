# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
import math
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        
        def dfs(node,low,high):
            if node is None: 
                return True
            if low>=node.val or node.val>= high:
                return False
            else: 
                l=dfs(node.left,low, node.val)
                r=dfs(node.right,node.val,high)
                return l and r
        
        return dfs(root,-math.inf,+math.inf)
        
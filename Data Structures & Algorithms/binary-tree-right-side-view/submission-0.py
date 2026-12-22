# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
             return []
        
        out=[]
        piles=deque([root])
        while piles:
            current=[]
            for i in range(len(piles)):
                node=piles.popleft()
                current.append(node.val)
                if node.left:
                    piles.append(node.left)
                
                if node.right:
                    piles.append(node.right)

            out.append(current[-1])
        
        return out 
                
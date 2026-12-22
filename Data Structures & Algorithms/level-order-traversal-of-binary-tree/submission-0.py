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
        out=[[root.val]]
        files=deque([root])
         
        while files:
            current=[]
            for i in range(len(files)):
                node=files.popleft()
                if node.left:
                    files.append(node.left)
                    current.append(node.left.val)
                if node.right:
                    files.append(node.right)
                    current.append(node.right.val)
            if len(current)>=1:
                out.append(current)
        
        return out
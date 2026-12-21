# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSametree(self,p,q):
        if p is None and q is None:
            return True 
        if (p is None and q is not None) or (q is None and p is not None):
            return False 
        
        if self.isSametree(p.left, q.left) and self.isSametree(p.right, q.right) and p.val == q.val:
            return True 
        else:
            return False

    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if root is None:
            if subRoot is None:
                return True
            else:
                 return False 

        if self.isSametree(root,subRoot) or self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot):
            return True
        else:
            return False
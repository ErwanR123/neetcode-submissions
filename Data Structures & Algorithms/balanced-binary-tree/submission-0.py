# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        res= 0
        def depth(root):
            nonlocal res
            
            if root is None:
                return 0
            l=depth(root.left)
            r=depth(root.right)
            res=max(res, abs(l-r))
            return 1+max(l,r)
        
        depth(root)
        if res>1:
            return False 
        else:
            return True
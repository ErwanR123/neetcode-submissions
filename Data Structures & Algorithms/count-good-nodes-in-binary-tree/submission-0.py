# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0

        def dfs(node,max_node):
            if node is None: 
                return 0
            
            l=dfs(node.left,max(max_node,node.val))
            r=dfs(node.right,max(max_node,node.val))

            if max_node<=node.val:
                return 1+r+l
            else:
                return r+l
            
        
        res=dfs(root,root.val )
        return res
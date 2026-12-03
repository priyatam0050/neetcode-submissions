# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root==None:
            return root
        if root.left==None and root.right==None:
            return root
        self.swap(root)
        return root
        
    def swap(self,root):
        if root==None:
            return
        temp_left=root.left
        root.left=root.right
        root.right=temp_left
        self.swap(root.left)
        self.swap(root.right)
        
        
        
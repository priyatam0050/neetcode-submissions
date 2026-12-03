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
        k=[]
        k.append(root)
        while len(k)!=0:
            temp=k.pop()
            temp.left,temp.right=temp.right,temp.left
            if temp.left:
                k.append(temp.left)
            if temp.right:
                k.append(temp.right)
        return root
        
        
        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root==None:
            return True
        
        def depth(root):
            if root==None:
                return 0
            elif root.left!=None:
                return 1+depth(root.left)
            else:
                return 1+depth(root.right)
        temp=[root]
        while len(temp)!=0:
            height_left=0
            height_right=0

            k=temp.pop()
            if k.left!=None:
                temp.append(k.left)
                height_left=depth(k.left)
            if k.right!=None:
                temp.append(k.right)
                height_right=depth(k.right)

            if abs(height_right-height_left)>1:
                return False
        return True
            
            


            
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p==None and q==None:
            return True
        if p==None and q!=None:
            return False
        if p!=None and q==None:
            return False
        temp=[p]
        temp1=[q]
        while len(temp)!=0 and len(temp1)!=0:
            k_left_exist=False
            k_right_exist=False
            k1_left_exist=False
            k1_right_exist=False
            if len(temp)!=len(temp1):
                return False
            k=temp.pop()
            k1=temp1.pop()
            if k.val!=k1.val:
                return False
            if k.left!=None:
                k_left_exist=True
                temp.append(k.left)
                
            if k.right!=None:
                k_right_exist=True
                temp.append(k.right)
            if k1.left!=None:
                k1_left_exist=True
                temp1.append(k1.left)
            if k1.right!=None:
                k1_right_exist=True
                temp1.append(k1.right)
            if k_left_exist!=k1_left_exist:
                return False
            if k_right_exist!=k1_right_exist:
                return False
            
            
        return True
        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
       if root==None:
        return 0
       res=1
       flag=True
       temp=[root]
       while flag:
        temp1=temp
        temp=[]
        for i in temp1:
            if i.left!=None:
                temp.append(i.left)
            if i.right!=None:
                temp.append(i.right)
        for i in temp:
            print(i.val)
        if len(temp)>0:
            res+=1
        else:
            break
       return res
        
        
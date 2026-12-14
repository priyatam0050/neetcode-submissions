# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        temp=[root]

        def check(root):
            if not root:
                return True
            
            if root.left!=None:
                if root.left.val>root.val:
                    return False
                check(root.left)

            if root.right!=None:
                if root.right.val<root.val:
                    return False
                check(root.right)
            

        res=[]
        while temp:        
            k1=temp.pop()
            if check(k1)!=False:
                res.append(k1.val)
            if k1.left!=None:
                temp.append(k1.left)
            if k1.right!=None:
                temp.append(k1.right)
        res.sort()
        return res[k-1]

        
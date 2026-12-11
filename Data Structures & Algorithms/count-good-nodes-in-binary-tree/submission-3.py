# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res_count=0
        max_left=0
        max_right=0
        def check(root,high):
            nonlocal res_count
            #print(root.val,high)
            if not root :
                return
            if root.val>=high:
               
                high=root.val
                res_count+=1
            if root.left!=None:
                check(root.left,high)
            if root.right!=None:
                check(root.right,high) 
            return res_count
            
        return (check(root,-100000))

        
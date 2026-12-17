# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
       final=-1000000
       count=-1000000
       def check(root):
        nonlocal final
        nonlocal count
        if not root :
            return 0
        left=max(check(root.left),0)
        right=max(check(root.right),0)
        final=max(root.val+max(left,0)+max(right,0),final)
        return root.val+max(left,right)
       check(root)
       return final
            



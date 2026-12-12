# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        left_max=-1000000
        right_min=1000000
        if not root: 
            return True

        def max_check(root):
            
            nonlocal left_max
            if not root:
                return
            temp=root
            if temp.val<=left_max:
                return False

            if root.val>left_max:
                left_max=root.val
            

            if root.left!=None:
                max_check(root.left)
            if root.right!=None:
                max_check(root.right)
        def min_check(root):
            
            nonlocal right_min
            
            if not root:
                return
            if root.val>=right_min:
                return False

            if root.val<right_min:
                right_min=root.val
            if root.left!=None:
                min_check(root.left)
            if root.right!=None:
                min_check(root.right)
        
        temp=[root]
        while temp:
            left_max=-1000000
            right_min=1000000
            
            k=temp.pop()
            if k.left!=None:
                lef_check=max_check(k.left)
                if lef_check==False:
                    return False
                if k.val<=left_max:
                    return False
                temp.append(k.left)
            if k.right!=None:
                rig_check=min_check(k.right)
                if rig_check==False:
                    return False
                if k.val>=right_min:
                    return False
                temp.append(k.right)
        return True
            
            


        
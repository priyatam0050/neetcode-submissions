# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def list_values(root):
            temp=[root]
            root_list=[]
            while temp:
                k=temp.pop()
                root_list.append(k.val)
                if k.left!=None:
                    temp.append(k.left)
                if k.right!=None:
                    temp.append(k.right)
            return root_list


            

        temp=[root]
        temp1=[root]
        subRoot_list=list_values(subRoot)
        while temp:
            k=temp.pop()
            
            if k.val==subRoot.val:
                if list_values(k)==subRoot_list:
                    return True
            if k.left!=None:
                temp.append(k.left)
            if k.right!=None:
                temp.append(k.right)
        return False
            
        


            
            

        
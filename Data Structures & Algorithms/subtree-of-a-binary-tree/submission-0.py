# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def list_values(root,subRoot):
            temp=[root]
            root_list=[]
            while temp:
                k=temp.pop()
                root_list.append(k.val)
                if k.left!=None:
                    temp.append(k.left)
                if k.right!=None:
                    temp.append(k.right)
            temp=[subRoot]
            subRoot_list=[]
            while temp:
                k=temp.pop()
                subRoot_list.append(k.val)
                if k.left!=None:
                    temp.append(k.left)
                if k.right!=None:
                    temp.append(k.right)
            
            print(root_list)
            print(subRoot_list)
            return root_list==subRoot_list


            

        temp=[root]
        temp1=[root]
        while temp:
            k=temp.pop()
            
            if k.val==subRoot.val:
                if list_values(k,subRoot):
                    return True
            if k.left!=None:
                temp.append(k.left)
            if k.right!=None:
                temp.append(k.right)
        return False
            
        


            
            

        
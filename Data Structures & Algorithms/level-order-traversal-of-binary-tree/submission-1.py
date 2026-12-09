# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result=[]
        if not root:
            return result
        k=[root]
        flag=True
        res=[]
        res.append(k)
        final_res=[]
        p=0

        while flag:

            flag=False
            temp=p
            temp+=1
            res.append([])

            for i in res[p]:
                if i.left!=None:
                    flag=True
                    res[temp].append(i.left)
                if i.right!=None:
                    flag=True
                    res[temp].append(i.right)
            if flag==False:
                res.pop()
            p+=1
       
        for i in range(p):
            k3=[]
            for j in res[i]:
                k3.append(j.val)
            final_res.append(k3)
        return final_res
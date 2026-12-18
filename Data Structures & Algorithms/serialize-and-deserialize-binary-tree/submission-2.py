# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        
        temp=[root]
        final=[]
        result=""
        if not root:
            return result
        final.append(root.val)
        result+=str(root.val)
        p=0
        while p<len(temp):
            k=temp[p]
            
            if k.left!=None:
                final.append(k.left.val)
                result+='&'+str(k.left.val)
                temp.append(k.left)
            else:
                final.append("null")
                result+='&p'
            if k.right!=None:
                final.append(k.right.val)
                result+='&'+str(k.right.val)
                temp.append(k.right)
            else:
                final.append("null")
                result+='&p'
            p+=1
        
        #print(final)
        #print(result)
        return str(result)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
       if data=='':
            return
       else:
            res_list=data.split("&")
            root=TreeNode(int(res_list[0]))
            head=root
            #print(res_list)
            temp=[root]
            i=1
            p=0
            while i!=len(res_list)-1 and p<len(temp):
                k=temp[p]
                #print(k.val,res_list[i],res_list[i+1])
                if i<len(res_list) and res_list[i]!='p':
                    k.left=TreeNode(int(res_list[i]))
                    temp.append(k.left)
                if i+1<len(res_list) and res_list[i+1]!='p':
                    k.right=TreeNode(int(res_list[i+1]))
                    temp.append(k.right)
               
                p+=1
                i+=2
                    

                
                
       return head

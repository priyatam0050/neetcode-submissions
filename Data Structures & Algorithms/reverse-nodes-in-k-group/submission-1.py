# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        arr1=[]
        temp_head=head
        while temp_head:
            arr1.append(temp_head.val)
            temp_head=temp_head.next
        temp_len=int(len(arr1)/k)
        print(temp_len)
        res=[]
        temp2=0
        temp3=k

        for i in range(temp_len):
            arr2=arr1[temp2:temp3][::-1]
            for j in arr2:
                res.append(j)
            temp2=temp3
            temp3+=k
        for j in arr1[temp2:]:
            res.append(j)
        temp1_head=head
        for i in res:
            temp1_head.val=i
            temp1_head=temp1_head.next
        return head



        

        
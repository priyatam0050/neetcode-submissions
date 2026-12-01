# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        
        k=[]
        new_head=ListNode()
        for i in lists:
            head=i
            while head:
               k.append(head.val)
               head=head.next
        if len(k)==0:
            new_head=None
            return new_head
        k.sort()
        
       
        head=new_head
        for i in range(len(k)-1):
            new_head.val=k[i]
            temp=ListNode()
            new_head.next=temp
            new_head=new_head.next
        
        new_head.val=k[-1]
        new_head.next=None
        return head



               
       
    
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        l1=0
        l2=0
        temp=headA
        while temp:
            l1+=1
            temp=temp.next
        temp=headB
        while temp:
            l2+=1
            temp=temp.next
        t1=headA
        t2=headB
        if l2>l1:
            for i in range(abs(l1-l2)):
                t2=t2.next
        elif l2<l1:
            for i in range(abs(l1-l2)):
                t1=t1.next    
        while t1 and t2:
            if t1==t2:
                return t1
            t1=t1.next
            t2=t2.next
        return None


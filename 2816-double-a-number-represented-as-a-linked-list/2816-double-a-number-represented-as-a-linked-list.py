# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def doubleIt(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        t=head
        a=""
        while t:
            a+=str(t.val)
            t=t.next
        num=int(a)*2
        digits = [int(d) for d in str(num)]
        dummy=ListNode(0)
        curr=dummy
        for val in digits:
            curr.next=ListNode(val)
            curr=curr.next
        return dummy.next


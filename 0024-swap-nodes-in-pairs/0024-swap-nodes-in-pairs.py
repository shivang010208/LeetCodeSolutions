# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy=ListNode(0,head)
        prev=dummy
        while prev.next and prev.next.next:
            t1=prev.next
            t2=prev.next.next
            #interchanging
            t1.next=t2.next
            t2.next=t1
            prev.next=t2

            prev=t1
        return dummy.next



        


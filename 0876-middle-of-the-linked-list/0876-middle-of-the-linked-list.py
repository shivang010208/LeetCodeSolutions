# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        t=head
        l=0
        while t:
            l +=1
            t=t.next
        cur=head        
        for i in range (l//2):
            cur=cur.next
        return cur
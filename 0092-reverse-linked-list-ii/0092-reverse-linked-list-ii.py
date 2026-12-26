# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        li=[]
        curr=head
        while curr:
            li.append(curr.val)
            curr=curr.next
        lifinal=li[:left-1]+li[left-1:right][::-1]+li[right:]
        dummy=ListNode(0)
        curr=dummy
        for val in lifinal:
            curr.next=ListNode(val)
            curr=curr.next
        return dummy.next
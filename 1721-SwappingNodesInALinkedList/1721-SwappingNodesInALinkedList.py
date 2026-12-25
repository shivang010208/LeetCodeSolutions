# Last updated: 12/25/2026, 6:33:28 PM
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def getLength(self, head):
        length = 0
        curr = head
        while curr is not None:
            length += 1
            curr = curr.next
        return length

    def swapNodes(self, head, k):
        """
        :type head: ListNode
        :type k: int
        :rtype: ListNode
        """
        L = self.getLength(head)
        
        # 1-indexed positions
        pos1 = k
        pos2 = L - k + 1
        
        # If both positions point to the same node, no swap needed
        if pos1 == pos2:
            return head
        
        first = head
        for _ in range(pos1 - 1):
            first = first.next
            
        second = head
        for _ in range(pos2 - 1):
            second = second.next
            
        # Swap their values
        first.val, second.val = second.val, first.val
        
        return head
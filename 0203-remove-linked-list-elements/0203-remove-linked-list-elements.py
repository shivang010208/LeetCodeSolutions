class Solution(object):
    def removeElements(self, head, val):
        """
        :type head: Optional[ListNode]
        :type val: int
        :rtype: Optional[ListNode]
        """
        while head is not None and head.val == val:
            head = head.next

        if head is None:
            return None

        prev = head
        t = head.next

        while t is not None:
            if t.val == val:
                prev.next = t.next
            else:
                prev = t
            t = t.next

        return head
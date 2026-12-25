class Solution(object):
    def length(self, head):
        t1 = head
        l = 0
        while t1 is not None:
            l += 1
            t1 = t1.next
        return l

    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        if head is None:
            return None

        target = self.length(head) - n

        # Edge case: removing the head node
        if target == 0:
            return head.next

        t = head
        prev = None
        k = 0
        while t is not None:
            if k == target:
                prev.next = t.next
                break
            prev = t
            t = t.next
            k += 1

        return head
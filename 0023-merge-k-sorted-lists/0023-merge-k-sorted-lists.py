class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        values = []
        for head in lists:
            curr = head
            while curr:
                values.append(curr.val)
                curr = curr.next

        values.sort()

        t=ListNode(0)
        curr=t
        for val in values:
            curr.next=ListNode(val)
            curr=curr.next
        return t.next
            
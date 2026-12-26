class Solution(object):
    def reverseList(self, head):
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def removeNodes(self, head):
        # 1. Reverse the list
        head = self.reverseList(head)

        # 2. Keep only nodes >= max value seen so far
        max_val = head.val
        curr = head
        while curr.next:
            if curr.next.val < max_val:
                curr.next = curr.next.next   # delete smaller node
            else:
                max_val = curr.next.val      # update running max
                curr = curr.next

        # 3. Reverse back to original order
        return self.reverseList(head)
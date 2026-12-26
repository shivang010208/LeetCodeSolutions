# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        li = []
        t = head
        while t:
            li.append(t.val)
            t = t.next

        n = len(li)
        max_sum = 0
        for i in range(n // 2):
            twin_sum = li[i] + li[n - 1 - i]
            if twin_sum > max_sum:
                max_sum = twin_sum

        return max_sum
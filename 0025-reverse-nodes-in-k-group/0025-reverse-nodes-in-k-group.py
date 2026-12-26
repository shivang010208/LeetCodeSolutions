# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        t=head
        l=0
        while t:
            l+=1
            t=t.next
        ans=[]
        values=[]
        curr=head
        for i in range(l//k):
            for j in range(k):
                ans.append(curr.val)
                curr=curr.next
            values.append(list(ans[::-1]))
            ans=[]
        flat = [item for sublist in values for item in sublist]
        while curr:
            flat.append(curr.val)
            curr=curr.next
        t1=ListNode(0)
        curr=t1
        for val in flat:
            curr.next=ListNode(val)
            curr=curr.next
        return t1.next


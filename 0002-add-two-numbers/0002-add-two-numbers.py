# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution(object):

  def addTwoNumbers(self, l1, l2):
    # Convert l1 linked list to a normal Python list first
    list1 = []
    curr = l1
    while curr:
      list1.append(curr.val)
      curr = curr.next

    # Convert l2 linked list to a normal Python list first
    list2 = []
    curr = l2
    while curr:
      list2.append(curr.val)
      curr = curr.next

    # --- Your exact original logic ---
    num1 = 0
    num2 = 0
    k = 1

    for i in range(len(list1)):
      num1 += k * list1[i]
      k *= 10

    k = 1

    for i in range(len(list2)):
      num2 += k * list2[i]
      k *= 10

    total = num1 + num2
    stri = str(total)
    ans_list = list(stri)[::-1]
    # ----------------------------------

    # Convert the resulting list back into a ListNode linked list
    dummy = ListNode(0)
    curr = dummy
    for digit in ans_list:
      curr.next = ListNode(int(digit))
      curr = curr.next

    return dummy.next
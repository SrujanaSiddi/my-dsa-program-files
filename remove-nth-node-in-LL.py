# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        count = 0
        temp = head
        while temp:
            count += 1
            temp = temp.next
        if count == n:
            return head.next
        count -= n
        temp = head
        for i in range(count-1):
            temp = temp.next
        temp.next = temp.next.next
        return head
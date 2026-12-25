# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head:
            return None
        if not head.next:
            return head
        t1 = head
        t2 = head.next
        temp = head.next
        while t1.next and t2.next:
            t1.next = t2.next
            t1 = t1.next
            t2.next = t1.next
            t2 = t2.next
        t1.next = temp
        return head
        
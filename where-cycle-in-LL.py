# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        if not head:
            return None
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                slow = head
                # why? because just because pointers met doesnt mean it is the start of cycle
                # it just means that there is a cycle if we start from there the head and fast
                # it will meet exactly at the starting point since fast travels twice as fast as slow
                while slow != fast:
                    slow = slow.next
                    fast = fast.next
                return slow
        return None
           

        
# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addOne(self, head):
        if not head:
            return ListNode(1)
        def helper(curr):
            if not curr.next:
                val = curr.val
                val += 1
                curr.val = val % 10
                carry = val // 10
                return carry
            carry = helper(curr.next)
            
            val = curr.val
            val += carry
            curr.val = val % 10
            carry = val // 10
            return carry
        temp = head
        carry = helper(temp)
        if carry:
            node = ListNode(1, head)
            head = node
        return head
        
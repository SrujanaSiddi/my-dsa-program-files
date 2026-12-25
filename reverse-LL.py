# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head:
            return head
        curr = head
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev




        # arr = []
        # temp = head
        # count = 0
        # while temp:
        #     arr.append(temp.val)
        #     temp = temp.next
        #     count += 1
        # temp = head
        # for i in range(count-1,-1,-1):
        #     temp.val = arr[i]
        #     temp = temp.next
        # return head
        
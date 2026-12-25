# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def getIntersectionNode(self, headA, headB):
        """
        :type head1, head1: ListNode
        :rtype: ListNode
        """
        temp1 = headA
        temp2 = headB
        istemp1 = True
        istemp2 = True
        while temp1 or temp2:
            if temp1 == temp2 and temp1 is not None:
                return temp1
            elif temp1 is None:
                if istemp1:
                    temp1 = headB
                else:
                    temp1 = headA
                istemp1 = not istemp1
                continue
            elif temp2 is None:
                if istemp2:
                    temp2 = headA
                else:
                    temp2 = headB
                istemp2 = not istemp2
                continue
            temp1 = temp1.next
            temp2 = temp2.next
        return None
        
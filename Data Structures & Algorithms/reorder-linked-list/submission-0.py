# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # first half stays ordered
        # second half reorders itself by being in between elements

        # fast and slow 2 pointer
        slow = head
        fast = head

        while slow and fast:
            slow = slow.next
            fast = fast.next.next
        
        # slow ends on the begining of the next reorderer
        # reverse the slow list
        rev = slow
        while slow:
            t = slow.next
            t.next = rev
            rev = t
            slow = slow.next

        first = head
    
        while rev:
            t = head.next
            head.next = rev
            head.next.next = t
            rev = rev.next
            head = head.next.next

        return first



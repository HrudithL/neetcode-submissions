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
        prev = None
        slow = head
        fast = head

        while slow and fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        
        # if we only have 1 element return out 
        if not prev:
            return

        # break the list on prev and slow boundary
        prev.next = None

        l1 = head
        l2 = slow

        # reverse l2
        prev = None
        while l2:
            next = l2.next
            l2.next = prev
            prev = l2
            l2 = next
        l2 = prev
        # merge l1 and l2
        while l1 and l2: # l2 will always be >= length to l1
            l1next = l1.next
            l1.next = l2
            l2next = l2.next
            l2.next = l1next if l1next else l2next
            l1 = l1next
            l2 = l2next


        
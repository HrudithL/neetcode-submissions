# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # we can think of it as 2 pointers where one goes to the nth node headstart and slow one then follows
        slow, fast = head, head

        for _ in range(n):
            fast = fast.next
        
        # now slow and fast move until fast is the last element in the list. At this point slow is the element before the one to be removed

        if not fast:
            return slow.next
        
        while fast.next:
            slow, fast = slow.next, fast.next
        
        # skip over the next element and assign to 2 spaces in front
        slow.next = slow.next.next

        return head

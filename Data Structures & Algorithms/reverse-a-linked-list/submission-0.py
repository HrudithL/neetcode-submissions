# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        currhead = ListNode(head.val)
        head = head.next
        while head != None:    
            tmp = ListNode(head.val)
            tmp.next = currhead
            currhead = tmp
            head = head.next
        return currhead


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        s = head
        count = 0
        while s:
            s = s.next
            count += 1
    
        # 1 2 3 4 5    n = 1
        target = count - n

        if target == 0:
            return head.next

        print(count, target)
        start = head
        prev = None
        while target > 0:
            prev = head
            head = head.next
            target -= 1
        

        prev.next = head.next
        return start
        

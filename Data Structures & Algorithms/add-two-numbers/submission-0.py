# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        sumlist = ListNode()
        head = sumlist

        while l1 or l2:
            sumnode = ListNode()
            l1val, l2val = 0, 0
            if l1:
                l1val = l1.val
                l1 = l1.next
            if l2:
                l2val = l2.val
                l2 = l2.next

            sum = l1val + l2val + carry
            carry = sum // 10
            
            sumnode.val = sum % 10
            sumlist.next = sumnode
            sumlist = sumlist.next

            
        
        if carry:
            sumlist.next = ListNode(carry)
        return head.next

        
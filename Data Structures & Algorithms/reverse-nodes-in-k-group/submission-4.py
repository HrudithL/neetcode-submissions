# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        def revlist(head):
            check = head
            for _ in range(k):
                if not check:
                    return (head, None, 0)
                check = check.next

            count = 0
            curr, prev = head, None
            while curr and count < k:
                next = curr.next
                curr.next = prev

                prev = curr
                curr = next

                count += 1

            return (prev, curr, count)
            
        ans = ListNode()
        dummy = ans
        while head:

            # build a reversed list for k elements
            rev, next, count = revlist(head)
            # print(rev.val, next, count)

            if count == k:
                ans.next = rev
                ans = head
                head.next = next
            else:
                ans.next = head

            head = next
            
            # print(ans.val, head.val)

        return dummy.next

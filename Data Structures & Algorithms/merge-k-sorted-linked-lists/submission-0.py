# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        def merge2lists(l1, l2):
            head = ListNode()
            s = head
            while l1 and l2:
                if l1.val < l2.val:
                    head.next = l1
                    l1 = l1.next
                else:
                    head.next = l2
                    l2 = l2.next

                head = head.next

            if l1:
                head.next = l1
            else:
                head.next = l2
            
            return s.next

        if not lists:
            return None
        
        while len(lists) > 1:
            mergedlists = []
            for i in range(1, len(lists), 2):
                mergedlists.append(merge2lists(lists[i], lists[i-1]))
            if len(lists) % 2 == 1:
                mergedlists.append(lists[-1])
            lists = mergedlists

        
        return lists[0]
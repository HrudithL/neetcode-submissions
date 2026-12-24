"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        locs = {}
        revlocs = {}
        copyhead = Node(0)
        copy = copyhead
        start = head
        while head:
            copy.next = Node(head.val)
            locs[copy.next] = head
            revlocs[head] = copy.next
            head = head.next
            copy = copy.next

        copyhead = copyhead.next
        start = copyhead
        while copyhead:
            if locs[copyhead].random:
                copyhead.random = revlocs[locs[copyhead].random]
            copyhead = copyhead.next
        return start

            

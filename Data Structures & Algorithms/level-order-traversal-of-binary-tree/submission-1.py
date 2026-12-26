# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # every node, return a list of lists of each layer that you have seen so far
        # merge the left and the right from the begining of the list of lists down

        
        if not root:
            return []

        queue = deque()
    
        ans = []
        queue.append(root)
        
        while queue:
            n = len(queue)
            curr = []
            for _ in range(n):
                node = queue.popleft()
                curr.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            ans.append(curr)

        return ans

        
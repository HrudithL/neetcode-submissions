# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # bfs take the rightmost element at each level

        if not root: 
            return []

        ans = []

        curr = [root]
        
        while curr:
            ans.append(curr[-1].val)
            next = []
            for i in curr:
                if i.left:
                    next.append(i.left)
                if i.right:
                    next.append(i.right)
                
            curr = next
        
        return ans
                
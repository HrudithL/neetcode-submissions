# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # diameter is everything above it to the bottom 
        # or the max depth left and the right added
        maxx = -1
        def depth(node):
            nonlocal maxx
            if not node:
                return 0
            
            l = depth(node.left)
            r = depth(node.right)
            maxx = max(l+r, maxx)
            return max(l, r) + 1
        depth(root)
        return maxx
        
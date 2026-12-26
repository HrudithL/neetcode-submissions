# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # is the max of everything that came from above less than current value, if so this is a good node
    

        def dfs(node, maxx):
            if not node:
                return 0
            
            if node.val >= maxx:
                return dfs(node.left, node.val) + dfs(node.right, node.val) + 1
            return dfs(node.left, maxx) + dfs(node.right, maxx)
        
        return dfs(root, -float('inf'))

    
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        node = root

        if not node:
            return None
        
        if p.val <= node.val <= q.val or p.val >= node.val >= q.val:
            return node
        
        l = self.lowestCommonAncestor(node.left, p, q)
        r = self.lowestCommonAncestor(node.right, p, q)

        if not l:
            return r
        return l
    


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        kth = None
        count = k
        def inorder_traversal(node):
            nonlocal kth, count
            if not node:
                return

            inorder_traversal(node.left) 
            count -= 1
            if count == 0:
                kth = node.val
            inorder_traversal(node.right)

        inorder_traversal(root)
        return kth

        

            
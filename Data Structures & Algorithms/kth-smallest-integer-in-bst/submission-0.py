# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        kth = None
        def preorder_traversal(node, count):
            nonlocal kth
            if not node:
                return None

            l = preorder_traversal(node.left, count + 1)
            if count == k:
                kth = node
            r = preorder_traversal(node.right, count + 1)

            return node

            
        
        print(preorder_traversal(root, 0).val, kth)
        return 0

        

            
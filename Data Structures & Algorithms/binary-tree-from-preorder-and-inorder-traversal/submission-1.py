# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        mapping = {}
        for i, val in enumerate(inorder):
            mapping[val] = i


        def builder(root):
            if not preorder or not inorder:
                return None

            root = TreeNode(preorder [0])
            mid = mapping[preorder[0]]
            root.left = builder(preorder[1:mid + 1], inorder[ :mid])
            root.right = builder(preorder[mid + 1:], inorder[mid + 1:])

            return root
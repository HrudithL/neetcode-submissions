# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        # mapping = {}
        # for i, val in enumerate(inorder):
        #     mapping[val] = i

        # def builder(pre_l, pre_r, in_l, in_r):
        #     if pre_l > pre_r or in_l > in_r:
        #         return None

        #     root = TreeNode(preorder[pre_l])
        #     mid = mapping[preorder[pre_l]]


        #     root.left = builder(pre_l + 1, pre_l + mid - in_l, in_l, mid - 1)
        #     root.right = builder(pre_l + mid - in_l + 1, pre_r, mid + 1, in_r)

        #     return root
        
        # return builder(0, len(preorder)-1, 0, len(inorder) - 1)





        if len(preorder) == 0 or  len(inorder) == 0:
            return None

        root = TreeNode(preorder [0])
        mid = inorder.index(preorder[0])
        root.left = self.buildTree(preorder[1:mid + 1], inorder[ :mid])
        root.right = self.buildTree(preorder[mid + 1:], inorder[mid + 1:])

        return root
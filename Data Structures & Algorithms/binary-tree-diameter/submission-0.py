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

        def depth(node, count):
            if not node:
                return count - 1 


            left = depth(node.left, count + 1)
            right = depth(node.right, count + 1)
            dist = (left + right) - 2 * count
            return max([left, right, dist])
        return depth(root, 0)
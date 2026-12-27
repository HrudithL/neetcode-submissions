# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        # inorder and preorder traversal attached together
        inorder, preorder = [], []

        def traverse(node):
            if not node:
                return
            
            preorder.append(str(node.val))
            traverse(node.left)
            inorder.append(str(node.val))
            traverse(node.right)

        traverse(root)
        print('in: ', ','.join(inorder), 'pre: ', ','.join(preorder))
        return ','.join(inorder) + '|' +','.join(preorder)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # rebuild from inorder and preorder traversal

        if data[0] == '|':
            return None

        inorder, preorder = data.split('|')
        inorder = inorder.split(',')
        preorder = preorder.split(',')

        print('deserial')
        print(inorder, preorder)

        mapping = {}
        for i, v in enumerate(inorder):
            mapping[v] = i


        def build(pre_l, pre_r, in_l, in_r):
            if pre_l > pre_r and in_l > in_r:
                return None
            
            mid = mapping[preorder[pre_l]]
            node = TreeNode(int(preorder[pre_l]))
            node.left = build(pre_l + 1, pre_l + mid - in_l, in_l, mid - 1)
            node.right = build(pre_l + mid - in_l + 1, pre_r, mid + 1, in_r)
            return node

        return build(0, len(preorder)-1, 0, len(inorder)-1)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        queue = []
        queue.append(root)

        ans = []

        while queue:
            valid = False
            n = len(queue)
            
            next = []
            for i in range(n):
                if queue[i]:
                    next.append(queue[i].left)
                    next.append(queue[i].right)
                    valid = True
            
            if valid:
                for i in queue:
                    if i:
                        ans.append(str(i.val))
                    else:
                        ans.append('None')   

            queue = next

        return ','.join(ans)


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # every nodes left child is 2k + 1 and right is 2k + 2 where k is current index in array

        # every childs parent is (k - 1) // 2

        nodes = data.split(',')
        if nodes[0] == '':
            return None

        n = len(nodes)
        
        def build(i):
            if i >= n:
                return None
            if nodes[i] == 'None':
                return None
            
            node = TreeNode(int(nodes[i]))

            # # check if left child
            # if ((i - 1) // 2) * 2 == i - 1:
            #     parent.left = node
            # else:
            #     parent.right = node
                       
                
            node.left = build(2 * i + 1)
            node.right = build(2 * i + 2)

            return node
            
        return build(0)

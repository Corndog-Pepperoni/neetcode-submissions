# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "None"

        tree = []
        q = deque([root])
        
        while q:
            node = q.popleft()

            # If the curr node is the end of a path, just add None and stop adding nodes from
            # that path
            if not node:
                tree.append("None")
            # If the curr node is real, add it to the tree and continue adding its children to
            # be processed
            else:
                tree.append(str(node.val))
                q.append(node.left)
                q.append(node.right)

        # Transform the list into a str, where the elements are separated by ,
        return ','.join(tree)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # Get the vals and check if there even is a tree to begin with
        vals = data.split(',')
        if vals[0] == 'None':
            return None
        
        root = TreeNode(int(vals[0]))
        q = deque([root])
        # Use an index to keep track of which part of the string your're on
        index = 1

        while q:
            node = q.popleft()

            # Build the left child and add it to the queue to be processed
            if vals[index] != 'None':
                node.left = TreeNode(int(vals[index]))
                q.append(node.left)
            index += 1

            # Build the right child and add it to the queue to be processed
            if vals[index] != "None":
                node.right = TreeNode(int(vals[index]))
                q.append(node.right)
            index += 1

        return root
        
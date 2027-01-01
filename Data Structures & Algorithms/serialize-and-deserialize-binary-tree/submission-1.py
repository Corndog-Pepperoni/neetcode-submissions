# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        # Preorder traversal: root > left > right
        tree = []

        def dfs(node):
            # Add null nodes
            if not node:
                tree.append("None")
                return

            # Append the node as a str because .join() requires a str input
            tree.append(str(node.val))

            # Build the left and right sides of the tree
            dfs(node.left)
            dfs(node.right)

            return
        
        dfs(root)
        # Transform the list into a str, where the elements are separated by ,
        return ",".join(tree)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # Transform the string into a list
        vals = data.split(',')
        # Use an index to keep track of which part of the string you're on
        self.index = 0

        def dfs():
            # If the curr node is null, don't add it to the tree; just append the index to get
            # the next val
            if vals[self.index] == "None":
                self.index += 1
                return
            
            # Build the tree (don't forget to convert the str element to an int)
            node = TreeNode(int(vals[self.index]))
            self.index += 1

            # Build the left and right subtrees
            node.left = dfs()
            node.right = dfs()

            # Return the node
            return node

        return dfs()

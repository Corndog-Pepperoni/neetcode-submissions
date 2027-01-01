# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Map the vals of inorder to their index
        indexes = {val: index for index, val in enumerate(inorder)}
        
        # Used to determine the root of every subtree
        self.preorderIndex = 0

        def dfs(l, r):
            # As soon as l passes r, there are no more nodes to process
            # l and r are inclusive boundaries, meaning both indices are included in the curr
            # subtree; when l == r, there's still one node left to construct
            if l > r:
                return None

            # Get the root of the curr tree
            rootVal = preorder[self.preorderIndex]

            # Incrememnt the preorder index for the root of the next tree
            self.preorderIndex += 1

            # Start making the tree and find mid from the hash map
            root = TreeNode(rootVal)
            mid = indexes[rootVal]

            # Construct the left and right sides of the tree
            # root.left will always be constructed first before root.right, and preorder
            # always puts the left vals first before going right, which is why preorderIndex
            # works
            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)

            return root
        
        # Start with full range
        return dfs(0, len(inorder) - 1)
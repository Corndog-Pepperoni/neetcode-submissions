# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # DFS
        # In a BST, every node must fit within a valid val range decided by all its ancestors
        # For the root, the allowed range is -inf to inf
        # The node's val going left must be less than the parent, so the upper bound decreases
        # The node's val going right must be more than the parent, so the lower bound grows
        def valid(node, lower, upper):
            if not node:
                return True
            # If the node doesn't satisfy the valid val range decided by all its ancestors
            if not lower < node.val < upper:
                return False

            # Ensure the left and right sides of the curr node are valid
            return valid(node.left, lower, node.val) and valid(node.right, node.val, upper)

        # Start with the root and its infinite bounds
        return valid(root, float('-inf'), float('inf'))

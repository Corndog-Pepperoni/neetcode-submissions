# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Iterative DFS (iterative traversal)

        # Create stack that stores nodes we still need to visit and a curr pointer that tells
        # what node is being processed
        stack = []
        curr = root

        # Continue while there are unexplored subtrees or nodes left to revisit
        while stack or curr:
            # Go as far left as possible, saving nodes to visit later
            while curr:
                stack.append(curr)
                curr = curr.left
            # Pop the next smallest node now that its left subtree is finished
            curr = stack.pop()

            # Check if the current node is the kth smallest element
            if k == 1:
                return curr.val
            k -= 1

            # Go to the right side of the node
            # Explore the right subtree
            # If no right child exists, curr becomes None, allowing us to skip
            # the inner loop and backtrack using the stack on the next iteration
            curr = curr.right
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Use neg inf in case all the nodes are negative
        self.maxSum = float('-inf')

        def dfs(node):
            if not node:
                return 0

            # Get the max path of the left and right sides, ignoring paths that evaluate to
            # negative sums since they only bring the sum down (we're trying to maximize)
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Recalculate the max sum, which can include the left and right sides linked by
            # the root node
            self.maxSum = max(self.maxSum, left + node.val + right)

            # Return the max path sum from the current node so that the parent can use it to
            # calculate their max path sum
            return node.val + max(left, right)

        dfs(root)
        return self.maxSum
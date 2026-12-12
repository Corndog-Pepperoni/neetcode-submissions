# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxVal):
            # Reached the end of a path
            if not node:
                return 0
            
            # If the current node x is greater than any other node in its path to itself, then
            # a good node is found
            if node.val >= maxVal:
                res = 1
                maxVal = node.val
            # Otherwise, no good node was found
            elif node.val < maxVal:
                res = 0
            
            # Check for good nodes to the left and to the right
            res += dfs(node.left, maxVal)
            res += dfs(node.right, maxVal)
            return res
        
        return dfs(root, root.val)
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
    
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counter = k

        def dfs(node):
            nonlocal counter

            if not node:
                return

            # Search the left side for the kth smallest element
            if node.left:
                left = dfs(node.left)
                # Explicitly check against None since 0 is a valid node val
                if left is not None:
                    return left

            # If the kth smallest element was reached, return it
            if counter == 1:
                return node.val
            # Otherwise, decrement the counter because we have visited the current node
            counter -= 1

            # Search the right side for the kth smallest element
            if node.right:
                right = dfs(node.right)
                # Explicitly check against None since 0 is a valid node val
                if right is not None:
                    return right
        
        return dfs(root)
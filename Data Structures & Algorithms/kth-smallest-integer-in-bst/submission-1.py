# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Stores all the vals of the BST in sorted order
        sorted = []

        # Traverse the BST and add all the vals to sorted
        def dfs(node):
            nonlocal sorted

            if not root:
                return

            if node.left:
                dfs(node.left)

            sorted.append(node.val)

            if node.right:
                dfs(node.right)

        # Build the sorted array
        dfs(root)

        # Return the kth smallest element (k is 1 indexed, so subtract 1)
        return sorted[k - 1]

        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        sorted = []

        def dfs(node):
            nonlocal sorted

            if not root:
                return

            if node.left:
                dfs(node.left)

            sorted.append(node.val)

            if node.right:
                dfs(node.right)

        dfs(root)
        print(sorted)
        return sorted[k - 1]

        
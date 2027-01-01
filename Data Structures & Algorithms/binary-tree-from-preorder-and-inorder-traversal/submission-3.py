# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # The preorder index tells which node to create next
        # The inorder index tells when the subtree is finished
        self.preIndex = self.inIndex = 0

        # Use a limit (which is a node val) that tells when to stop building a subtree
        def dfs(limit):
            # If there are no nodes to create
            if self.preIndex >= len(preorder):
                return None
            # If the inorder index reaches the limit, it means the subtree is finished
            # constructing
            # Ex: the limit of a left subtree would be the root, so when inorder reaches the
            # root, it means the left subtree is fully constructed
            if inorder[self.inIndex] == limit:
                self.inIndex += 1
                return None
            
            # Start constructing the tree
            root = TreeNode(preorder[self.preIndex])
            # Increment the preorder index for the next tree
            self.preIndex += 1

            # Construct the left and right sides of the tree
            root.left = dfs(root.val)
            root.right = dfs(limit)

            return root

        # There is no limit to begin with
        # Subtrees with an infinite limit stop when preorder is exhausted
        return dfs(float('inf'))
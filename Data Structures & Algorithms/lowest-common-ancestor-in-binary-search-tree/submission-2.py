# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # If p and q aren't in the tree, or p or q aren't given
        if not root or not p or not q:
            return None
        # If p and q are on the left side of the curr ancestor
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        # If p and q are on the right side of the curr ancestor
        elif p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        # If p and q vals are on opposite sides or if p/q and the curr ancestor are equal
        # to each other
        else:
            return root

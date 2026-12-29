# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        stack = [root]
        # Map every node in the tree to its max depth
        heights = {}

        while stack:
            # Only pop from the stack if you're going to process the popped node
            # In this case, we do not want to process the node until we have went all the way
            # down the tree
            curr = stack[-1]

            # If there's a left child and that child hasn't been processed
            if curr.left and curr.left not in heights:
                stack.append(curr.left)
            # If there's a right child and that child hasn't been processed
            elif curr.right and curr.right not in heights:
                stack.append(curr.right)
            # If both children have already been processed
            else:
                curr = stack.pop()

                # Take the max depths of the left and right subtrees of the curr node
                left = heights.get(curr.left, 0)
                right = heights.get(curr.right, 0)

                # If there's an imbalanced subtree, then the entire tree is imbalanced
                if abs(left - right) > 1:
                    return False

                # Store the max depth between the left and right subtrees that the parent node
                # can use in calculating its max depth
                heights[curr] = 1 + max(left, right)

        return True

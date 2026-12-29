# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        stack = [root]
        heights = {}
        diameter = 0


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
            # If both children have already been processed, then we can calculate the diameter
            # of the curr node
            else:
                curr = stack.pop()

                # Calculate the heights of the left and right subtrees and connect them to the
                # curr node
                left = 1 + heights.get(curr.left, -1)
                right = 1 + heights.get(curr.right, -1)

                # Calculate the diameter
                diameter = max(diameter, left + right)

                # Store the max depth between the left and right subtrees that the parent node
                # can use in calculating its max diameter
                heights[curr] = max(left, right)

        return diameter
            

            
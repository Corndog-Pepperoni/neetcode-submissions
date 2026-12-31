# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        q = deque()

        # Keep track of the node and its max val along its path
        q.append((root, root.val))

        while q:
            node, maxVal = q.popleft()

            # If there are no nodes in the path greater than the curr one
            if node.val >= maxVal:
                res += 1
                maxVal = node.val

            # Add the children to the deque
            if node.left:
                q.append((node.left, maxVal)) 
            if node.right:
                q.append((node.right, maxVal))

        return res
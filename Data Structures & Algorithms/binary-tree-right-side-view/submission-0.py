# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # BASIC BFS
        res = []
        q = collections.deque()
        q.append(root)
        
        while q:
            # Initiate a new level for each step down the tree
            level = []

            # For every node at that level
            for i in range(len(q)):
                node = q.popleft()
                # If the node exists (no null vals)
                if node is not None:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                # Add the rightmost val to the result
                res.append(level[-1])
        
        return res
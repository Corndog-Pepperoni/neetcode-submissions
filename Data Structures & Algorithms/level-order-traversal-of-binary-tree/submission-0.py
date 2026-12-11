# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # BASIC BFS
        levels = []
        q = collections.deque()
        q.append(root)

        while q:
            # Initiate a new level for each step down the tree
            level = []
            # For every node at that level
            for i in range(len(q)):
                node = q.popleft()
                if node:
                    # Append its value and add its children to the queue for the next level
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            # If there were any nodes at the curr level, add the level to levels
            if level:
                levels.append(level)
            
        return levels
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # BFS
        # In a BST, every node must fit within a valid val range decided by all its ancestors
        # For the root, the allowed range is -inf to inf
        # The node's val going left must be less than the parent, so the upper bound decreases
        # The node's val going right must be more than the parent, so the lower bound grows

        if not root:
            return True

        # Create a deque containing the root and its range of valid vals
        q = deque([(root, float('-inf'), float('inf'))])

        # While there are still nodes to process
        while q:
            # Get the first node and its lower and upper bounds
            node, lower, upper = q.popleft()
            
            # If the val doesn't satisfy the range, the tree isn't a BST
            if not lower < node.val < upper:
                return False
            # If the curr node has a left child, add it and its bounds to the queue
            if node.left:
                q.append((node.left, lower, node.val))
            # If the node has a right child, add it and its bounds to the queue
            if node.right:
                q.append((node.right, node.val, upper))
        
        # If not one node was invalid, then the entire tree is a BST
        return True
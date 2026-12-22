"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        
        # Create copies where .next for a node in head points to a copy of itself
        # This replicates the hash map without ever needing one
        # Ex: A.next == A'
        #     B.next == B'
        #     C.next == C'
        curr = head
        while curr:
            # Create new node
            new = Node(curr.val)
            # Put the new node in between the curr node and its next node
            new.next = curr.next
            curr.next = new
            # Move to the next node in the orignal head linked list
            curr = new.next

        new = head.next

        # Connect random pointers
        curr = head
        while curr:
            # Not null, the end of the linked list
            if curr.random:
                # curr.next is the copy of curr
                # Set the random attribute of the copy to the copy of the node the original
                # points to
                # Ex: A'.random = C' where A' is curr.next and C (original) is curr.random
                curr.next.random = curr.random.next
            # Go to the next orignal node (no copy)
            curr = curr.next.next

        # Seperate the two linked lists
        curr = head
        while curr:
            # The curr's copy
            copy = curr.next
            # Remove the copy from the linked list where curr.next is the copy and copy.next
            # is the next original node
            curr.next = copy.next

            if copy.next:
                copy.next = copy.next.next
            curr = curr.next

        return new
        
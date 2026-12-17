# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head

        # If there is still a fast.next, then the next of that might be () and we can access that
        # What we cannot do is try to access fast.next.next when we are already at the end of the linked
        # list because fast.next will be () and the next of that is nonexistent
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            # If they're in the same spot
            if slow == fast:
                return True
            
        return False
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # If we keep l and r n distance apart and continue moving them until r hits the end, l
        # will land right on the val of the linked list that needs to be removed
        # We need the val before l, however, so use a dummy node that l starts at so that, in
        # the end, l lands on the val before the val that needs to be removed

        # Insert dummy node
        dummy = ListNode(0, head)
        l, r = dummy, head

        # Expand the distance between l and r until they are n + 1 distance apart
        for _ in range(n):
            r = r.next

        # Keep moving both pointers together until r reaches the end of the linked list
        while r:
            r = r.next
            l = l.next

        # Now that l is on the val whose .next attribute needs to be changed, change its .next
        # attribute to point to the next node of the next node (.next.next)
        l.next = l.next.next
        
        return dummy.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # Create dummy node and assign the previous group
        prevGroup = dummy = ListNode(0, head)

        while True:
            # If there are fewer than k nodess left, leave the nodes as they are
            kth = prevGroup
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            # Define the start of the next group
            nextGroup = kth.next

            # Reverse the curr segment
            # prev starts at the next group so that it can incorporate the reconnection into
            # the reversal itself
            # prevGroup.next represents the start of the curr group
            prev, curr = nextGroup, prevGroup.next
            while curr != nextGroup:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            # Reconnect
            # prevGroup.next still points to the original head of the curr group,
            # which is now the tail after reversal
            newTail = prevGroup.next

            # Connect the prev group's tail to the newly reversed curr group's head
            prevGroup.next = kth

            # The curr group's tail becomes the prev group's tail for the next iteration
            prevGroup = newTail

        return dummy.next
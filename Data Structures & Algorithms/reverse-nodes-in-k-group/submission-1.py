# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # Create dummy node and assign the previous group
        prevGroup = dummy = ListNode(0, head)
        # Assign the start of the curr group that is to be reversed
        CurrGroup = prevGroup.next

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
            prev, curr = None, CurrGroup
            while curr != nextGroup:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            # Link the end of the prev group to the start of the curr group and link the end
            # of the curr group to the start of the next group
            # This step also links the last reversable group to the remaining elements; the
            # loop will then break on the next iteration when it finds that there are fewer
            # than k nodes left
            prevGroup.next, CurrGroup.next = kth, nextGroup
            # Reassign what will be the prev and curr groups
            prevGroup, CurrGroup = CurrGroup, nextGroup

        return dummy.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head

        # Use slow and fast pointers to find the middle of the list
        # For odd lengths, the first half (slow) will have one more node than the second (fast)
        # For even lengths, the first half (slow) will have two more nodes than the second (fast)
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse the linked list of the second half
        curr = slow.next
        prev = slow.next = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        # Merge the first and second halves together
        first, second = head, prev
        while second:
            # When you switch the order of first and second, you lose the rest of the vals you need to
            # merge, so use temp pointers that you can reassign first and second to so that you can
            # continue merging the rest of the vals
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2

            
            

        
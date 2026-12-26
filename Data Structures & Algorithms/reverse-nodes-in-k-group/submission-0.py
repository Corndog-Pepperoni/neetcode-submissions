# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prevGroup = dummy
        startCurrGroup = prevGroup.next

        while True:
            kth = self.getKth(prevGroup, k) # TODO: define getKth
            if not kth:
                break
            nextGroup = kth.next

            # reverse
            prev, curr = None, startCurrGroup
            while curr != nextGroup:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            prevGroup.next, startCurrGroup.next = kth, nextGroup
            prevGroup, startCurrGroup = startCurrGroup, nextGroup

        return dummy.next

    def getKth(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(None)
        new = dummy
        first, second = l1, l2

        carry = 0
        while first or second or carry:
            # Get vals
            val1 = first.val if first else 0
            val2 = second.val if second else 0

            # New digit
            nodeSum = val1 + val2 + carry
            # If nodeSum >= 10, then the carry is the next digit onward
            # Get these digits by simply removing the ones place using floor division
            carry = nodeSum // 10
            # Get the ones digit
            nodeSum = nodeSum % 10
            new.next = ListNode(nodeSum)

            # Update pointers
            new = new.next
            first = first.next if first else None
            second = second.next if second else None
            
        return dummy.next

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 or not list2:
            # Return the linked list with values
            return list1 or list2

        # Set the first value of the merged list
        if list1.val < list2.val:
            newList = ListNode(list1.val)
            list1 = list1.next
        else:
            newList = ListNode(list2.val)
            list2 = list2.next
        
        # end stays at the end of the merged linked list so that we can continue adding vals to it
        end = newList
        while list1 and list2:
            if list1.val < list2.val:
                end.next = ListNode(list1.val)
                list1 = list1.next
            else:
                end.next = ListNode(list2.val)
                list2 = list2.next
            
            # Keep the end at the end of the merged linked list
            end = end.next
        
        # Add whatever is left to the end of the merged linked list
        end.next = list1 or list2

        return newList

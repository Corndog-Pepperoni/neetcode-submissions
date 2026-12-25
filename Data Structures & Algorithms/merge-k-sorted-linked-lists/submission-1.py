# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        
        # Keep merge sorting every pair in lists until there is one linked list
        # Ex: there are six linked lists in lists; merge every pair; now there is three; merge
        # every pair; now there is two; merge every pair; now there is one
        while len(lists) > 1:
            # Six linked lists become three in mergedList
            mergedLists = []
            
            # Merge sort every pair in lists
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                mergedLists.append(self.mergeList(l1, l2))
            
            # Lists now becomes a list of merged pairs
            lists = mergedLists
        
        return lists[0]

    def mergeList(self, l1, l2):
        # The dummy serves as direct access to the start of the merged linked list
        dummy = ListNode()
        # The tail is what will be manipulated to build the merged linked list
        tail = dummy

        # Merge the two linked lists
        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            # We assigned the next node for the tail, but we never actually moved tail to the
            # next node
            tail = tail.next
        
        # Whatever is leftover, add it to the list
        if l1:
            tail.next = l1
        if l2:
            tail.next = l2

        # dummy.next gives the start of the merged linked list
        return dummy.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Initialize min heap
        minHeap = []
        
        # enumerate takes the index and a var called node that is automatically assigned to
        # the first ListNode of the respective list in lists
        for index, node in enumerate(lists):
            if node:
                # heapq uses the < operator to compare elements
                # By default, Python doesn't know how to compare ListNode objects
                # heapq first compares the ListNodes using the provided node vals
                # If two vals are the same, then it compares their indexes
                # i acts as a tiebreaker when two node vals are the same
                heapq.heappush(minHeap, (node.val, index, node))

        # The dummy node serves as direct access to the start of the merged linked list
        dummy = ListNode()
        # The tail is what will be manipulated to build the merged linked list
        tail = dummy

        # While there are still items in the minHeap
        while minHeap:
            # Get the val, index, and respective node based on the smallest val then index
            currVal, currIndex, currNode = heapq.heappop(minHeap)

            # Add the node to the merged linked list
            tail.next = currNode
            # Move the tail pointer to the node that was just added
            tail = tail.next

            # If the node's linked list in lists still has nodes that need processing, add its
            # next node to the minHeap
            if currNode.next:
                heapq.heappush(minHeap, (currNode.next.val, currIndex, currNode.next))
                
        # dummy.next gives the start of the merged linked list
        return dummy.next
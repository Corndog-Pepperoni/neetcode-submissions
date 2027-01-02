import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Create a min heap
        # The kth largest element is the smallest number of the k largest elements
        min_heap = []
        heapq.heapify(min_heap)

        # Keep adding to the heap and keep its size k
        for num in nums:
            heapq.heappush(min_heap, num)
            if len(min_heap) > k:
                    heapq.heappop(min_heap)
        
        return min_heap[0]
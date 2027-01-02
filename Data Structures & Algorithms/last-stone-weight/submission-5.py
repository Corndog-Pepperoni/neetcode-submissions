class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Turn stones into a max heap
        stones = [-s for s in stones]
        heapq.heapify(stones)

        # Keep running the simulation until one stone stands
        while len(stones) > 1:
            # first will always be more than or equal to second because of the properties of a
            # max heap
            # Pop both stones as if they were equal weights; only add back the one that
            # stands, if any
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)

            # Push the remaining weight back as a negative number to maintain the simulated
            # max heap
            if second > first:
                heapq.heappush(stones, first - second)

        
        return -stones[0] if stones else 0
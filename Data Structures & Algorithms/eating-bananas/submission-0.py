class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Don't search piles's vals, search for k bananas to be within h time
        l, r = 1, max(piles)
        # Set the min amount of bananas to eat per hr to the highest val that consumes every
        # pile in one shot each (found with max(piles))
        bananas = r

        while l <= r:
            k = (l + r) // 2
            # Keep track of how long it takes to each k bananas per hour for each pile
            time = 0

            for i in range(len(piles)):
                # Ceiling division; what's the min WHOLE num of k bananas that can consume the
                # curr pile?
                time += -(-piles[i] // k)
            
            # If eating k bananas per hour takes to long, it means we need to find a bigger val
            # that will be within h time limit
            # Move the left pointer next to k
            if time > h:
                l = k + 1
            else:
                # We move the right pointer behind k bananas
                # A new solution found would therefore mean that k is guarunteed to be smaller
                # than the current val of bananas since we're searching numbers less than the
                # last k val (no need for min(bananas, k))
                bananas = k
                r = k - 1

        return bananas

            

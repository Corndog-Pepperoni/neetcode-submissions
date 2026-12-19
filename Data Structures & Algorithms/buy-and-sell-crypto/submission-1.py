class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Use two pointers
        # First pointer
        l = profit = 0

        # Right pointer
        for r in range(len(prices)):
            # If an increasing sequence is found, it means profit is being made
            if prices[l] < prices[r]:
                # Calculate the profit and compare it to the curr profit
                profit = max(profit, prices[r] - prices[l])
            # If the sequence is not increasing, then have l follor r until an increasing sequence is found
            else:
                l = r
            
        return profit
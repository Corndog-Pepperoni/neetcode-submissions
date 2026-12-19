class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Use two pointers
        l, r = 0, 1
        profit = 0

        # Until the window reaches the end of prices
        while r < len(prices):
            # If prices at l is less than, prices at r, it means we are making profit
            if prices[l] < prices[r]:
                # Calculate the profit and compare it to the curr profit
                profit = max(profit, prices[r] - prices[l])
            # If prices at l is more than or equal to r, then make l follow r until an increasing sequence
            # is found
            else:
                l = r
            r += 1

        return profit
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # start from initial position: buy day 1, sell day 2
        l, r = 0, 1
        # set extrema
        maxProfit = 0
        
        while l < r and r < len(prices):
            # calculate profit
            profit = prices[r] - prices[l]
            # update maxProfit
            maxProfit = max(maxProfit, profit)
            # is it a loss?
            if profit <= 0:
                # move when you buy (l) to the current low point (r)
                l = r
            # move right pointer
            r += 1

        return maxProfit

            
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        l, r = 0, 1

        while l < r < len(prices):
            maxProfit = 0
            profit = prices[r] - prices[l]
            #move the right pointer
            if profit >= 0:
                r += 1
                res = max(res, profit)
            #move the left pointer
            else:
                l = r
                r += 1

        return res
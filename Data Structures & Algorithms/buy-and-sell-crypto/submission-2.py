class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProf = 0
        val = float('inf')

        for i in range(len(prices)):
            if prices[i] < val:
                val = prices[i]
            else:
                maxProf = max(maxProf, prices[i] - val)

        return maxProf
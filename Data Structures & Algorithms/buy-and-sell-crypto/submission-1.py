class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        profit = 0
        buy = prices[0]
        for i in range(1, len(prices)):
            profit = max(profit, prices[i] - buy)
            buy = min(prices[i], buy)
        return profit
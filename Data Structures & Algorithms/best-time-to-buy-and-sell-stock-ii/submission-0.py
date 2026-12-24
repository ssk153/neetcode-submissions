class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        total = 0

        for i in range(len(prices)-1):
            buy = prices[i]
            sell = prices[i + 1]
            profit = sell - buy
            if profit > 0:
                total += profit 
        return total
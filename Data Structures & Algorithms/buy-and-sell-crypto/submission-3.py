class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy_price = prices[0]

        for price in prices:
            max_profit = max(price - buy_price, max_profit)
            
            if price < buy_price:
                buy_price = price

        return max_profit
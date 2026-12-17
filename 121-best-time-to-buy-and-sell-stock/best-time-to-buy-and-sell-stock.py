class Solution(object):
    def maxProfit(self, prices):
        min_price = prices[0]
        best = 0 
        for price in prices:
            min_price = min(price,min_price)
            best = max(best,price-min_price)
        return best        
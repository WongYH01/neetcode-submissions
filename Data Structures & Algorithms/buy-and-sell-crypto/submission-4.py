class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        biggest_profit = 0
        smallest_buy_price = 101

        for i in range(0,len(prices)):
            smallest_buy_price = min(smallest_buy_price,prices[i])

            # because if buy and sell on the same day will result in profit of 0, so can do this at the current price
            biggest_profit = max(biggest_profit,prices[i]-smallest_buy_price)
        
        return max(0,biggest_profit)

            
            
            

        
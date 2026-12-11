class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i=0
        profit=0
        while i<len(prices)-1:
            for j in range(i+1,len(prices)):
                if profit<prices[j]-prices[i]:
                    profit=prices[j]-prices[i]
            i+=1
        return profit
        
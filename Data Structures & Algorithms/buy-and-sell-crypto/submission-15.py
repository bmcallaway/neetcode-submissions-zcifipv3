class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 0
        maxProf = 0
        while r < len(prices):
            maxProf = max(maxProf, prices[r] - prices[l])
            r += 1
            while l < r and r < len(prices) and prices[l] >= prices[r]:
                l += 1
        
        return maxProf

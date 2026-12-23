class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b = res = 0
        for s in range(1, len(prices)):
            cur = prices[s] - prices[b]
            res = max(cur, res)
            if prices[s] < prices[b]:
                b = s
        return res

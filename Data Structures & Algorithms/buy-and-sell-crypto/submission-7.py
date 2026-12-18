class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        left = 0

        for i in range(left + 1, len(prices)):
            res = max(prices[i] - prices[left], res)
            if prices[left] > prices[i]:
                left = i

        return res

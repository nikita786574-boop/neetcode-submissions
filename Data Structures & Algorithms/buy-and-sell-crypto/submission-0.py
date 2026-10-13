class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m = prices[0]
        b_r = 0
        for i in range(1, len(prices)):
            if m <= prices[i]:
                b_r = max(b_r, prices[i] - m)
            m = min(m, prices[i])
        return b_r
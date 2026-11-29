class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # res = 0
        # l = 0
        # for r in range(1,len(prices)):
        #     curr = prices[r]-prices[l]
        #     print(l, r)
        #     print(curr)
        #     while curr < res and l<r:
        #         l += 1
        #         curr = prices[r]-prices[l]
        #     res = max(res, curr)
        # return res

        maxProfit = 0
        minBuy = prices[0]
        for i in prices:
            maxProfit = max(maxProfit, i-minBuy)
            minBuy = min(minBuy, i)
        return maxProfit
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfits = [0] * len(prices)
        for i in range(len(prices)):
            for j in range(i, len(prices)):
                preVal = 0
                if i - 2 > -1:
                    preVal = max(maxProfits[0:i - 1])
                maxProfits[j] = max(maxProfits[j], preVal + prices[j] - prices[i] )
                # print(maxProfits)
        # print(maxProfits)
        return max(maxProfits)
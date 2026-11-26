class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        minCosts = [float('inf')] * (len(cost) + 1)
        minCosts[0] = 0
        minCosts[1] = 0
        for i in range(2, len(minCosts)):
            minCosts[i] = min(minCosts[i - 1] + cost[i - 1], minCosts[i - 2] + cost[i - 2])
        return minCosts[-1]
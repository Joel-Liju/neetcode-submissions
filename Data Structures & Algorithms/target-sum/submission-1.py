class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        def dfs(i, val):
            if i >= len(nums):
                if val == target:
                    return 1
                else:
                    return 0
            if (i,val) in cache:
                return cache[(i,val)]

            cache[(i,val)] = dfs(i + 1, val + nums[i]) + dfs(i + 1, val - nums[i])
            # print(cache)
            return cache[(i, val)]
        return dfs(0,0)
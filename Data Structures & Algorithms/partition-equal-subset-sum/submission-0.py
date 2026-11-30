class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # that is smart, so the idea is that, if there is a way to get to the halfway point, then there is a way for 2 sets. 
        halfSum = sum(nums) / 2
        if int(halfSum) != halfSum:
            return False
        sumSet = set()
        sumSet.add(0)
        for i in range(len(nums) - 1, -1, -1):
            tempVals = []
            for val in sumSet:
                tempSum = val + nums[i]
                if tempSum == halfSum:
                    return True
                tempVals.append(tempSum)
            for val in tempVals:
                sumSet.add(val)
        return False

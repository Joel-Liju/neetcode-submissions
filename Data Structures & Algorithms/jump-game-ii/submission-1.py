class Solution:
    def jump(self, nums: List[int]) -> int:
        jc = 0
        i = 0

        while i < len(nums) - 1:
            pos = i + 1
            lar = i + 1 + nums[i + 1]
            for j in range(i + 1, i + nums[i] + 1):
                if j < len(nums) - 1:
                    dist = j + nums[j]
                    # print(dist)
                    if dist >= lar:
                        lar = dist
                        pos = j 
                else:
                    pos = len(nums)
                    break
            # print(lar, pos)
            i = pos
            jc += 1
        return jc

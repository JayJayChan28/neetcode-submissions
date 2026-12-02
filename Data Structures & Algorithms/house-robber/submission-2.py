class Solution:
    def rob(self, nums: List[int]) -> int:
        maximum = 0 
        res = [0] * len(nums)
        print(res)
        if not nums:
            return 0
        for i in range(len(res)):
            if i == 0:
                res[i] = nums[i]
            elif i == 1:
                res[i] = max(res[i-1], nums[i])
            else:
                maximum = max(res[i-2] + nums[i], res[i - 1])
                res[i] = maximum
        return res[-1]
            
            



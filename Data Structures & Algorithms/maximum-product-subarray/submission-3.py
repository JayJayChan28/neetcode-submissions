class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)

        curr_min = 1
        curr_max = 1

        for i in range(len(nums)):
            tmp_max = curr_max
            curr_max = max(curr_max * nums[i], curr_min * nums[i], nums[i])
            curr_min = min(tmp_max * nums[i], curr_min * nums[i], nums[i])
            res = max(res, curr_max)
        return res

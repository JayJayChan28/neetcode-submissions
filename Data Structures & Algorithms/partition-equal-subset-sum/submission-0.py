class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False

        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for i in range(len(nums) - 1, -1, -1):
            nextDP = dp.copy()          # already has every "skip" sum
            for t in dp:
                nextDP.add(t + nums[i]) # just add the "take" sums
            dp = nextDP

        return target in dp
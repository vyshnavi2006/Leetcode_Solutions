class Solution:
    def findMin(self, nums: list[int]) -> int:
        nums = sorted(nums)
        return nums[0]
        
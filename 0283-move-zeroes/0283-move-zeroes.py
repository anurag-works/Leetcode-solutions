class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i = -1
        j = 0
        while j < len(nums):
            if nums[j] != 0:
                i += 1
                nums[i],nums[j] = nums[j],nums[i]

            j += 1
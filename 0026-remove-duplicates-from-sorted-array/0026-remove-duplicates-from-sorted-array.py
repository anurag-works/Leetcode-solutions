class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 0
        j = 1

        for j in range(len(nums)):
            if nums[j] != nums[i]:
                i += 1
                nums[i],nums[j] = nums[j],nums[i]

        return i+1

        
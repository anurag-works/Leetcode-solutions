class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mdict = {}
        for i in range(len(nums)):
            remain = target - nums[i]
            if remain in mdict:
                return [i,mdict[remain]]
            else:
                mdict[nums[i]] = i
        
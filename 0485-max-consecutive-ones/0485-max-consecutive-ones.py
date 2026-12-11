class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxi = 0
        return_max = 0

        for x in nums:
            if x == 1:
                maxi += 1

            if x == 0:
                return_max = max(maxi,return_max)
                maxi = 0

            return_max = max(maxi,return_max)


        return return_max
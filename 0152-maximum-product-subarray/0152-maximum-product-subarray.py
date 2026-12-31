class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxi = mini = result = nums[0]

        for x in nums[1:]:
            if x < 0:
                maxi, mini = mini, maxi

            maxi = max(x, maxi * x)
            mini = min(x, mini * x)

            result = max(result, maxi)

        return result
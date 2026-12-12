class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        even = 0
        for x in nums:
            x = str(x)
            even +=1 if len(x) % 2 == 0 else 0 

        return even
        
class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        maxi = -1

        for i in range(len(arr)-1,-1,-1):
            curr = arr[i]
            arr[i] = maxi
            maxi = max(curr,maxi)

        return arr
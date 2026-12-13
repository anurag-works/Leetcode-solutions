class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        i = 0

        while i < len(arr):
            if arr[i] == 0:
                for j in range(len(arr)-1, i, -1):
                    arr[j] = arr[j-1]

                if i != len(arr)-1:
                    arr[i+1] = 0

                i += 2
            else:
                i += 1
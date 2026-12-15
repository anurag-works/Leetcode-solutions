class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = heights.copy()

        for i in range(len(expected)-1):
           for j in range(len(expected)-i-1):
              if expected[j] > expected[j+1]:
                 expected[j], expected[j+1] = expected[j+1], expected[j]

        x = 0
        for i in range(len(heights)):
            if heights[i] != expected[i]:
                x += 1

        return x
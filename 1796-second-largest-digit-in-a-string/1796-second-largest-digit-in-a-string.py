class Solution:
    def secondHighest(self, s: str) -> int:
        firstmax = -1
        secmax = -1

        for x in s:
            if x.isdigit():
                num = int(x)

                if num > firstmax:
                    secmax = firstmax
                    firstmax = num

                elif num < firstmax and num > secmax:
                    secmax = num

        return secmax
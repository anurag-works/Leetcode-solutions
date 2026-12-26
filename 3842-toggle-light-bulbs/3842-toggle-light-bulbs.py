class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mdict = {}
        lst = []

        for x in bulbs:
            mdict[x] = mdict.get(x,0) + 1

        for key,values in mdict.items():
            if values % 2 != 0:
                lst.append(key)

        lst.sort()
        return lst

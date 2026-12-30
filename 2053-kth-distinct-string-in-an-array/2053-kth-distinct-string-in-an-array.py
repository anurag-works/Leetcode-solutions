class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mdict = {}
        for x in arr:
            mdict[x] = mdict.get(x,0) + 1

        lst = []

        for key,value in mdict.items():
            if value == 1:
              lst.append(key)

        return "" if len(lst) < k else lst[k-1]

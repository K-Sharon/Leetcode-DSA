class Solution:
    def secondHighest(self, s: str) -> int:
        res=set()
        for i in s:
            if i.isdigit():
                res.add(int(i))
        res=list(res)
        res.sort(reverse=True)
        print(res)
        if len(res)<2:
            return -1
        else:
            return res[1]
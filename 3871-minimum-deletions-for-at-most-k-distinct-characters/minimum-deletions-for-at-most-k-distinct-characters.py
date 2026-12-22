class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count=set(s)
        l=len(count)
        res=[]
        for i in count:
            res.append(s.count(i))
        res.sort(reverse=True)
        return sum(res[k:])



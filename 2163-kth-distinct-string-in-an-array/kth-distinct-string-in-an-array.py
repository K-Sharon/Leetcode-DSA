class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen=set()
        rank=[]
        for i in arr:
            if i not in rank and i not in seen:
                rank.append(i)
            elif i in rank:
                rank.remove(i)
            seen.add(i)
        if len(rank)==0 or len(rank)<k-1:
            return ""
        else:
            return rank[k-1]



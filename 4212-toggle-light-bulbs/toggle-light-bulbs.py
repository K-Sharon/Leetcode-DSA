class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        b=[0]*101
        for i in bulbs:
            if b[i]==0:
                b[i]=1
            else:
                b[i]=0
        res=[]
        for i in range(1,101):
            if b[i]==1:
                res.append(i)
        return res
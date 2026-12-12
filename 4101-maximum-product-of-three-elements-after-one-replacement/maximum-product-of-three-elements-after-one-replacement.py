class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        def pro(ls):
            res=1
            for i in ls:
                res*=i
            return abs(res)
        nums.sort(key=lambda x:abs(x))
        nums[-3]=10**5
        return pro(nums[-3:])

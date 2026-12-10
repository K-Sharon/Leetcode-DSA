class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic={}
        for i in range(len(nums)):
            dic[nums[i]]=i
        for i,j in operations:
            idx=dic[i]
            nums[idx]=j
            dic[j]=dic.pop(i)
        return nums
            
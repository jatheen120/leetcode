class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for x in operations:
            l=x[0]
            m=x[1]
            i=d[l]
            nums[i]=m
            d[m]=i
        return nums
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=len(nums)
        for i in range(0,len(nums)):
            if(nums[i]<0):
                nums[i]=nums[i]*-1
        nums.sort()
        x=nums[n-1]
        y=nums[n-2]
        z=100000
        return x*y*z


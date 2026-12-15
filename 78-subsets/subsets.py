class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        r=[]
        n=len(nums)

        for i in range(2**n):
            thu=[]
            for j in range(n):
                if i & (1<<j):
                    thu.append(nums[j])
            r.append(thu)

        return r
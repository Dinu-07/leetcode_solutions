class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        add = 0
        sub = 0
        for i in range(0,len(nums),2):
            add += nums[i]
        for i in range(1,len(nums),2):
            sub += nums[i]
        return add - sub
        
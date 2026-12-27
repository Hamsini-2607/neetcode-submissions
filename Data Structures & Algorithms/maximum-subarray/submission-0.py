class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr=nums[0]
        maxsum=nums[0]
        for i in range(1,len(nums)):
            
            curr=max(curr+nums[i],nums[i])
            maxsum=max(curr,maxsum)
        return maxsum

        
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res=0
        for i in range(len(nums)):
            mini=nums[i]
            maxi=nums[i]
            for j in range(i,len(nums)):
                mini=min(nums[j],mini)
                maxi=max(nums[j],maxi)
                res+=maxi-mini
        return res

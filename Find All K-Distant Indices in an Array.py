class Solution:
    def findKDistantIndices(self, nums: list[int], key: int, k: int) -> list[int]:
        res=[]
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[j]==key and abs(i-j)<=k:
                    res.append(i)
                    break
        return res

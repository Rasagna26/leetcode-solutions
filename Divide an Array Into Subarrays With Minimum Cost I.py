class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        nums1 = sorted(nums[1:])
        return nums[0] + nums1[0] + nums1[1]

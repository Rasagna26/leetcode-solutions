class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        d = {}
        c = 0
        for i in nums:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1
        for i in d:
            c += d[i] // 2
        remaining = len(nums) - (c * 2)
        return [c, remaining]

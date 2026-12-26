class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans=[]
        for i in range(len(bulbs)):
            if bulbs.count(bulbs[i])%2!=0 and bulbs[i] not in ans:
                ans.append(bulbs[i])
        return sorted(ans)

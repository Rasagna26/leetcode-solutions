class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        ans = []
        for i in range(len(matrix)):
            min_val = min(matrix[i])
            j = matrix[i].index(min_val)
            max_val = max(row[j] for row in matrix)
            if min_val == max_val:
                ans.append(min_val)
        return ans

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        rows = len(text1)
        cols = len(text2)

        dp = [0]*(cols+1)

        for i in range(rows):
            currRow = [0]*(cols+1)
            for j in range(cols):
                if text1[i] == text2[j]:
                    currRow[j+1] = 1 + dp[j]
                else:
                    currRow[j+1] = max(currRow[j],dp[j+1])
            dp = currRow
        return  dp[cols]

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])

        dp = [0]*(cols+1)
        dp[1] = 1
        for i in range(rows):
            curRow = [0]*(cols+1)
            for j in range(cols):

                if obstacleGrid[i][j] == 1:
                    curRow[j+1] = 0
                else:
                    curRow[j+1] = curRow[j] + dp[j+1]
            dp = curRow
        return dp[cols]


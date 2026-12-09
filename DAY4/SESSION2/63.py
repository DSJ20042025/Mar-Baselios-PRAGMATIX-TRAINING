
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid):
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        dp = [[0] * n for i in range(m)]

        if obstacleGrid[0][0] == 1:
            return 0

        dp[0][0] = 1

        # First row
        for col in range(1, n):
            if obstacleGrid[0][col] == 0:
                dp[0][col] = dp[0][col-1]

        # First column
        for row in range(1, m):
            if obstacleGrid[row][0] == 0:
                dp[row][0] = dp[row-1][0]

        # Remaining cells
        for row in range(1, m):
            for col in range(1, n):
                if obstacleGrid[row][col] == 1:
                    dp[row][col] = 0
                else:
                    dp[row][col] = (
                        dp[row-1][col] +
                        dp[row][col-1]
                    )

        return dp[m-1][n-1]

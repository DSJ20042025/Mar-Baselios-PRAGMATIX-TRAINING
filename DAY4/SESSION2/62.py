class Solution:
    def uniquePaths(self, m, n):
        dp = [[0] * n for i in range(m)] #create a dp matrix

        # First row
        for col in range(n):
            dp[0][col] = 1

        # First column
        for row in range(m):
            dp[row][0] = 1

        # Fill the remaining cells
        for row in range(1, m):
            for col in range(1, n):
                dp[row][col] = (
                    dp[row - 1][col] +
                    dp[row][col - 1]
                )

        return dp[m - 1][n - 1]
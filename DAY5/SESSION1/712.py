class Solution:
    def minimumDeleteSum(self,s1,s2):
        m, n = len(s1), len(s2)

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Calculate total ASCII sum of both strings
        total = sum(ord(c) for c in s1) + sum(ord(c) for c in s2)
        #or for ch in s1:
        #      total+=ord(ch)
        #   for ch in s2:
        #      total+=ord(ch)
       
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if s1[i - 1] == s2[j - 1]:
                    dp[i][j] = ord(s1[i - 1]) + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(
                        dp[i - 1][j],
                        dp[i][j - 1]
                    )

        
        return total - 2 * dp[m][n]
f=Solution()
print(f.minimumDeleteSum("sea","eat"))   
                
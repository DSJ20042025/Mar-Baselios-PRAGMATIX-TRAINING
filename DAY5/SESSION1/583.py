class Solution(object):
    def minDistance(self, w1, w2):
          m=len(w1)
          n=len(w2)
          dp=[[0]*(n+1) for _ in range(m+1)]
          #lcs dp
          for i in range(1,m+1):
              for j in range(1,n+1):
                   if w1[i-1]==w2[j-1]:
                            dp[i][j]=1+dp[i-1][j-1]
                   else:
                       dp[i][j]=max(
                                #top
                                dp[i - 1][j],
                                #left
                                dp[i][j - 1])
          lcs= dp[m][n] #destination value
          return (m+n)-2*lcs
f=Solution()
print(f.minDistance("leetcode","etco"))
        
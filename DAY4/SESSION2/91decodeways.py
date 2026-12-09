class Solution():
    def decodeways(self,str):
        if not str or str=='0':
         return 0
        n=len(str)
        dp=[0]*(n+1) #all value zeroes
        dp[0]=1
        dp[1]=1
        for i in range(2,n+1):
            #single digit
            oned=int(str[i-1:i])
            if 1<=oned<=9:
                dp[i]=dp[i]+dp[i-1]
            #two digit
            twod=int(str[i-2:i])
            if 10<=twod<=26:
               dp[i]=dp[i]+dp[i-2]
        return dp[n]
s=Solution()
print(s.decodeways("1234"))

    
class Solution(object):
    def dailyTemperatures(self, temp):
        stack=[]
        n=len(temp)
        ans=[0]*n
        for i in range (n-1,-1,-1):
            while stack and temp[i]>=temp[stack[-1]]:
                stack.pop()
            if stack:
                ans[i]=stack[-1]-i
            stack.append(i)
        return ans
s=Solution()
print(s.dailyTemperatures([73,74,75,71,69,72,76,73]))
        
        
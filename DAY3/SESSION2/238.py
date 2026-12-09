class Solution():
    def product(self,nums):
        n=len(nums)
        suffix=[0]*n
        prefix=[0]*n
        res=[0]*n
        #prefix
        prefix[0]=1
        for i in range(1,n):
            prefix[i]=prefix[i-1]*nums[i-1]
            suffix[n-1]=1
        for i in range(n-2,-1,-1):
                suffix[i]=suffix[i+1]*nums[i+1]
                #final answer
        for i in range(n):
                res[i]=prefix[i]*suffix[i]
        return res 
s=Solution()
print(s.product([1,2,3,4]))
        
            
        

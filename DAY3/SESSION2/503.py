class Solution(object):
    def nextGreaterElements(self, nums):
        stack=[]
        n=len(nums)
        res=[-1]*n
        #traverse array
        for i in range(2*n):
            curr=nums[i%n]
            #find next great
            while stack and nums[stack[-1]]<curr:
                ind=stack.pop()
                res[ind]=curr
                #pushing only the first pass indexes
            if i<n:
                stack.append(i)
            return res
        
nums=[1,2,1]
obj=Solution()
print(obj.nextGreaterElements(nums))      
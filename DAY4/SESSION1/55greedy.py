class Solution(object):
    def canJump(self, nums):
        n=len(nums)
        max=0
        for i in range(n):
            if i>max:
                return False
            x=i+nums[i]
            if x>max:
                max=x
            if x>=n-1:
                return True
        return True
s=Solution()
print(s.canJump([3,2,1,0,4]))
            
            
       
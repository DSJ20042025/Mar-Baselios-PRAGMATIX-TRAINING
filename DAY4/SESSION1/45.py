class Solution(object):
    def jump(self, nums):
        jump=0
        curr=0
        far=0
        n=len(nums)
        for i in range(n-1):
            far=max(far,i+nums[i])
            if i==curr:
                jump+=1
                curr=far
        return jump
    
s=Solution()
print(s.jump([2,3,0,1,4]))
       
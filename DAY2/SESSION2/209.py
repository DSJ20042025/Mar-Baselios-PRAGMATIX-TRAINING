class Solution(object):
    def minSubArrayLen(self, target, nums):
        left=0
        minLength=0
        total=0
        for right in range(len(nums)):
            total+=nums[right]
            if total>=target:
                minLength=min(minLength,right-left+1)
            total-=nums[left]
            left+=1
        return minLength
s=Solution()
print(s.minSubArrayLen(7,[2,3,1,2,4,3]))
            
            
            
            
        
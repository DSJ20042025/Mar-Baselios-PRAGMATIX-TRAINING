class Solution(object):
    def search(self, nums, target):
        
        l=0
        r=len(nums)-1
        while l<=r:
            m=l+r//2
            if nums[m]==target:
                return m
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1
        return -1
nums=[-1,0,3,5,9,12]
target=9
s=Solution()
print(s.search(nums,target))
            
                
            
            
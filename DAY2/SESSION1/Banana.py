class Solution(object):
    def minSpeed(self,nums,hr):
        l=1
        r=max(nums)
        while l<r:
            m=l+(r-l)//2
            hrs=0
            for num in nums:
                hrs+=(num+m-1)//m
                #time=no. of bunches/speed  ceilvalue
                if hrs<=hr:
                    r=m
                else:
                    l=m+1
        return l
s=Solution()
nums=[3,6,7,11]
hr=8
print(s.minSpeed(nums,hr))
        
        
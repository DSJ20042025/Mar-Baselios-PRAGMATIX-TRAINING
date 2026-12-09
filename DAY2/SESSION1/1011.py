class Solution(object):
    def minSpeed(self,weights,days):
        l=max(weights)
        r=sum(weights)
        while l<r:
            m=l+(r-l)//2
            cw=0
            d=1
            for weight in weights:
                if cw+weight>m:
                    d+=1
                    cw=0
                cw+=weight
            if d<=days:
                    r=m
            else:
                    l=m+1
        return l
s=Solution()
weights=[1,2,3,4,5,6,7,8,9,10]
days=5
print(s.minSpeed(weights,days))
        
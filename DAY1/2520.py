class Solution(object):
    def countDigits(self, num):
        c=0
        org=num
        while num>0:
             ld=num%10
             if org%ld==0:
                c+=1
             num=num//10
        return c
s=Solution()
print(s.countDigits(1248))
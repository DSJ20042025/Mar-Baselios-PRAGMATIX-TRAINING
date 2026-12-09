class Solution(object):
    def addDigits(self, num):
        while num>=10:
            tot=0
            while num>0:
                last=num%10
                tot+=last
                num//=10
            num=tot
        return num
s=Solution()
print(s.addDigits(38))                
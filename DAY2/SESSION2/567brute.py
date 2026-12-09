class Solution(object):
    def checkInclusion(self, s1, s2):
        n1,n2=len(s1),len(s2)
        if n1>n2:
            return False
        for i in range (n2-n1+1):
            if sorted(s2[i:i+n1])==sorted(s1):
                return True
        return False
s1="ab"
s2="eidbaooo"
s=Solution()
print(s.checkInclusion(s1,s2))
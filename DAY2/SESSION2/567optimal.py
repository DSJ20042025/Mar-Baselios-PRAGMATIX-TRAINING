class Solution(object):
    def checkInclusion(self, s1, s2):
        n1,n2=len(s1),len(s2)
        if n1>n2:
            return False
        s1count=[0]*26
        windcount=[0]*26
        for i in range (n1):
            s1count[ord(s1[i])-ord('a')]+=1
            windcount[ord(s2[i])-ord('a')]+=1
            
            #first window
        if s1count==windcount:
            return True
        
        #slide window
        for right in range(n1,n2):
            windcount[ord(s2[right])-ord('a')]+=1
            left=right-n1
            windcount[ord(s2[left])-ord('a')]-=1
            if s1count==windcount:
                return True
        return False
            
s1="ab"
s2="eidbaooo"
s=Solution()
print(s.checkInclusion(s1,s2))       
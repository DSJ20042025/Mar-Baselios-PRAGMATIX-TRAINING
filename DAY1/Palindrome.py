class Solution(object):
    def isPalindrome(self, x):
        if x<0:
            return False
        temp=x
        rev=0
        while x>0:
            lastdigit=x%10
            rev=rev*10+lastdigit
            x=x//10
        if(temp==rev):           
             return True
        else:
            return False
        
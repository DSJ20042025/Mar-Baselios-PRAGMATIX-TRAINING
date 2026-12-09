class Solution():
    def isValid(self,str):
        stack=[]
        #dict
        closing={')':'(',']':'[','}':'{'}
        for bracket in str:
            if bracket in closing:
                if not stack or stack.pop()!=closing[bracket]:
                    return False
                else:
                    stack.append(bracket)
            return not stack
str="{([])}"
s=Solution()
print(s.isValid(str))
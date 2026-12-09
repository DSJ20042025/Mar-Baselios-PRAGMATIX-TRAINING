class Solution(object):
    def lengthOfLongestSubstring(self, s):
        left=0
        maxLength=0
        hashSet=set()
        for right in range(len(s)):
            while s[right] in hashSet:
                 hashSet.remove(s[left])
                 left+=1
            hashSet.add(s[right])
            maxLength=max(maxLength,right-left+1)
        return maxLength
s="abcabcbb"
d=Solution()
print(d.lengthOfLongestSubstring(s))
            
                












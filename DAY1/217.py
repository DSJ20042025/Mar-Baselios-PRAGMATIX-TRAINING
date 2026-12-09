class Solution(object):
    def containsDuplicate(self, nums):
       dict={}
      
       for num in nums:
        if num in dict:
            return True
        dict[num]=1
       return False
nums=[1,2,3,1]
s=Solution()
print(s.containsDuplicate(nums))  

class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        stack=[]
        nextGreat={}
        for num in nums2:
            while stack and stack[-1]<num:
                small=stack.pop()
                nextGreat[small]=num
            stack.append(num)
            while stack:
                self.nextGreat[stack.pop()]=-1
            result=[]
            for num in nums1:
                result.append(nextGreat[num])
            return result
s=Solution()
print(s.nextGreaterElement([4,1,2],[1,3,4,2]))
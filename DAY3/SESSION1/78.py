class Solution(object):
    def subsets(self, nums):
        res=[]
        self.ops(0,nums,[],res)
        return res
    def ops(self,ind,nums,curr,res):
        #add current set
        res.append(curr[:])  #or curr.copy()
        for i in  range(ind,len(nums)):
            #choose
            curr.append(nums[i])
            #explore
            self.ops(i+1,nums,curr,res)
            #unchoose
            curr.pop()


nums=[1,2,3]
obj=Solution()
ans=obj.subsets(nums)
for i in ans:
    print(i)
       
        
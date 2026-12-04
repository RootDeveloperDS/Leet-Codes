class Solution:
    def constructTransformedArray(self, nums: List[int]) -> List[int]:
        size=len(nums)  
        result=[]
        for i in range(size):
            if nums[i]>0:
                j=(i+nums[i])%size
            elif nums[i]<0:
                j=(i-abs(nums[i]))%size
            else:
                j=i
            
            result.append(nums[j])


            
        return result 
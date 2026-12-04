class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:

        if len(nums)==1:return True

        inc=False
        desc=False

        for i in range(1,len(nums)):
            if nums[i-1]<nums[i]:inc=True
            if nums[i-1]>nums[i]:desc=True

        return not (inc and desc) # must be only inc or desc, not both.
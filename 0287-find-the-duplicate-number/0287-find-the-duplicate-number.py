class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        occured = set() # uses O(N) space 
        for i in range(len(nums)):
            if nums[i] in occured:#if already ocured , return
                return nums[i]
            occured.add(nums[i])
# T(N) = O(N)
# S(N) = O(N)
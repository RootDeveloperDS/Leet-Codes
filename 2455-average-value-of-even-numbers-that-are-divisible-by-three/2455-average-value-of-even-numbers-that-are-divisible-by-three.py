class Solution:
    def averageValue(self, nums: list[int]) -> int:
        ans = []
        for i in range(len(nums)):
            if nums[i]%6==0:
                ans.append(nums[i])
        
        return 0 if not ans else sum(ans) // len(ans)
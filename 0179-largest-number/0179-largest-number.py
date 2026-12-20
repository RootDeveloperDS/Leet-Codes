class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        nums = [str(n) for n in nums]

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):

                if int(nums[i] + nums[j]) > int(nums[j] + nums[i]):  # if a+b > b+a
                    nums[i], nums[j] = nums[j], nums[i]  # swap them

        ans = "".join(nums[::-1])  # join the list from reverse.

        # if first elem is 0 , then the full number must be 000 only.
        return "0" if ans[0] == "0" else ans

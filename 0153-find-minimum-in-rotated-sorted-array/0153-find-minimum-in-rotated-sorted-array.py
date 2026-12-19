class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, h = 0, len(nums) - 1

        while l < h:
            mid = (l + h) // 2
            if nums[mid] > nums[h]:  # means the min number is on right side.
                l = mid + 1
            else:  # nums[mid] <= nums[h], so min is at mid or to left.
                h = mid

        return nums[l] # return number at lowest index

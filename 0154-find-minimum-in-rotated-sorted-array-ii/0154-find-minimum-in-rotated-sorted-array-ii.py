class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, h = 0, len(nums) - 1

        while l < h:
            mid = (l + h) // 2

            if nums[mid] > nums[h]:  # if mid is big, min will be on right side, so l++
                l = mid + 1  # mid +1 : because mid > h, so mid cannot be minimum!

            elif nums[mid] < nums[h]:  # if mid is small min is on the left side, so h = mid
                h = mid

            else:  # if mid == h , simply reduce the h index.[handles the repeated values easily now]
                h -= 1

        return nums[l]

# T(N) = O(log n) average.
#      = O(N)     if the all values are same
# S(N) = O(1)  constant
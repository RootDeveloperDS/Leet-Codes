class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        return max(
            bisect.bisect_left(nums, 0),
            len(nums) - bisect.bisect_right(nums, 0)
        )
        # bisect module implements binary search ((O(log n)) time) to find insertion points in sorted lists
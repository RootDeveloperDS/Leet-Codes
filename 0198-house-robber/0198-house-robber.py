class Solution:
    def rob(self, nums: list[int]) -> int:
        max_two_houses_ago = 0
        max_if_skipped = 0
        for house_money in nums:
            # Choice 1: Skip this house -> keep max_if_skipped
            # Choice 2: Rob this house  -> house_money + max_two_houses_ago
            # dp[i] = max(dp[i-1],dp[i-2]+ nums[i])
            best_so_far = max(max_if_skipped, max_two_houses_ago + house_money)
            # Slide the window forward by one house:
            # Yesterday's "skipped" total becomes two houses ago
            max_two_houses_ago = max_if_skipped
            # Today's best total becomes the previous house's max for the next step
            max_if_skipped = best_so_far

        return max_if_skipped
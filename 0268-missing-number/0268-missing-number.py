class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # calc the series sum.
        # i.e sn = n/2 *(2a + (n-1)d)
        n = len(nums)
        # a => 0, n => n+1
        # so, expected_sum => (n + 1) / 2 * (2 * 0 + ((n + 1 - 1) * 1)), so collapses to,
        expected_sum = n * (n + 1) // 2

        return expected_sum - sum(nums)

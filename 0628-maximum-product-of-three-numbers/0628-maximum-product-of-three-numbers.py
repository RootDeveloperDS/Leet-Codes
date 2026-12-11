class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        """
maximum product of three numbers can only come from one of two combinations:

- The three largest numbers: max1 * max2 * max3
- The two smallest (most negative) numbers and the single largest number: min1 * min2 * max1
        
        """
        if len(nums) == 3:
            return nums[0] * nums[1] * nums[2]

        max1 = max2 = max3 = float("-inf")
        min1 = min2 = float("inf")

        for num in nums:
            if num >= max1:
                max3 = max2
                max2 = max1
                max1 = num
            elif num >= max2:
                max3 = max2
                max2 = num
            elif num > max3:
                max3 = num
            # seprate check for min numbers
            if num <= min1:
                min2 = min1
                min1 = num
            elif num < min2:
                min2 = num

        return max(min1 * min2 * max1, max1 * max2 * max3)
        

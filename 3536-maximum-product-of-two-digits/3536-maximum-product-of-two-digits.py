class Solution:
    def maxProduct(self, n: int) -> int:
        first = second = 0

        while n > 0:
            # get the largest 2 numbers and multiply them.
            digit = n % 10
            if digit >= first:
                second = first
                first = digit
            elif digit > second:
                second = digit
            n //= 10

        return first * second


# single pass O(N) time,and O(1) space

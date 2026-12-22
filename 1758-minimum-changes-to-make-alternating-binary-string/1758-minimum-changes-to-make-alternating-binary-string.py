class Solution:
    def minOperations(self, s: str) -> int:
        expected_digit = s[0]
        count = 0

        for actual_digit in s:
            if expected_digit != actual_digit:
                count += 1
            # print(expected_digit , actual_digit)
            expected_digit = (
                "1" if expected_digit == "0" else "0"
            )  # flip the expected digit

        return min(count, len(s) - count)
        # since, There are only two valid alternating patterns (0101... and 1010...). Every character that matches one pattern mismatches the other, so if your pattern costs "count" flips, the opposite pattern automatically costs "len(s) - count" flips.

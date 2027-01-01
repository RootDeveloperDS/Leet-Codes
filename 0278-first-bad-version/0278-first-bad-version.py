# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        l, h = 1, n

        while l < h:
            mid = (l + h) // 2
            if isBadVersion(mid):
                h = mid  # mid could be the first bad version
            else:  # mid must be False
                l = mid + 1  # mid is good, so search strictly right

        return h  # or l, both equal loop terminates.

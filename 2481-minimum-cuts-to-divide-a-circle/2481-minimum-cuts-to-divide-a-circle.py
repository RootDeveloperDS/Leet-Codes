class Solution:
    def numberOfCuts(self, n: int) -> int:
        if n == 1:
            return 0  # single circle need no cut.
        return n // 2 if n % 2 == 0 else n # even: n/2 diameter cuts; odd: n radial cuts

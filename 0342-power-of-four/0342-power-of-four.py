class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        # Method 1: normal math
        # if n<=0:
        #     return False
        # power = round(math.log(n,4))
        # return 4 ** power == n
        # =============
        # Method 2: bit Manipulation
        """
        Why Every Power of 4 Satisfies n % 3 == 1 .
        First, look at powers of 2 in binary—they all have exactly one 1 bit:
            - $2^0 = 1 \rightarrow \texttt{00001}_2$ (power of 4)
            - $2^1 = 2 \rightarrow \texttt{00010}_2$ (not power of 4)
            - $2^2 = 4 \rightarrow \texttt{00100}_2$ (power of 4)
            - $2^3 = 8 \rightarrow \texttt{01000}_2$ (not power of 4)
            - $2^4 = 16 \rightarrow \texttt{10000}_2$ (power of 4)
        """
        '''
        - Filter to powers of 2: n > 0 and (n & (n - 1)) == 0 isolates numbers with a single 1 bit.
        - Filter to even bit positions (0, 2, 4, 6...):
            Because $4 \equiv 1 \pmod 3$, raising 4 to any non-negative integer power $x$ gives:$$4^x \equiv 1^x \equiv 1 \pmod 3$$
            Meanwhile, powers of 2 that are not powers of 4 have the form $2 \cdot 4^x$, so:$$2 \cdot 4^x \equiv 2 \cdot 1 \equiv 2 \pmod 3$$
        '''
        return n > 0 and (n & (n - 1)) == 0 and n % 3 == 1

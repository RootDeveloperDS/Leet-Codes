class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)
        # returns , the perfect squares number , from 1 to n . 
        # i.e, int square root of the interger.

'''
eg,
print(math.isqrt(16))  # Output: 4
print(math.isqrt(17))  # Output: 4 (since 4^2 = 16 <= 17 < 5^2)
print(math.isqrt(0))   # Output: 0
'''
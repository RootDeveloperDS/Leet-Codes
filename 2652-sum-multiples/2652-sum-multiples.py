class Solution:
    def sumOfMultiples(self, n: int) -> int:
        summ = 0

        for num in range(1, n + 1): # from [1,2,...,n]
            if (
                num % 3 == 0 or num % 5 == 0 or num % 7 == 0
            ):  # if divisible by any 3,5,7.
                summ += num

        return summ

class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        summ = 0
        temp = x
        while temp:
            digit = temp %10
            temp = temp // 10
            summ += digit
        
        return summ if x % summ==0 else -1


        
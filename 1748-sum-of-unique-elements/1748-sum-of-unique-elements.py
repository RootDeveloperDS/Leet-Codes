class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        # we can create the frequency array of size 101,since there are only 1- 100 numbers in the constraints 
        freq=[0]*101
        print(len(freq))
        for num in nums:
            freq[num]+=1

        sum=0
        for i in range(101):
            if freq[i]==1:
                sum += i

        return sum
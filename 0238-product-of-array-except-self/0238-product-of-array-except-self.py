class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res = [1] * len(nums) # the result array here.

        prefix = 1
        for i in range(len(nums)):
            # niw calcutate the prefix prod and stre in the arr.
            res[i] = prefix # store the current prefix to i index
            prefix = prefix * nums[i] # and update the prefix for next element.
        # now calculate the new postfix directy and update the res array here only ,. 
        # this way we dont have to make the 2 prefix[] and suffix[] array to store and multiply them at last.
        
        # eg. for i/p => [1,2,3,4] 
        # res => [1,1,2,6]
        postfix = 1
        for i in range(len(nums)-1, -1, -1): # move from Left <- Right
            res[i] = res[i] * postfix
            postfix = postfix * nums[i]

        # now res => [24,12,8,6], return it.
        # print(res)
        return res

# according to question. the 
# - T(n) = O(N)
# - S(N) = O(1)  since question want to exclude the res array from calculation.
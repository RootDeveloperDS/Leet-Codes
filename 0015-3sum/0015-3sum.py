class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        ## BRUTE FORCE METHOD {gets TLE}

        ans = set()
        length = len(nums)
        nums.sort()  # sort so no repetintion set is found.
        for i in range(length):
            for j in range(i+1,length):
                for k in range(j+1, length):
                    if nums[i]+nums[j]+nums[k]==0:
                        # insert as tuple
                        ans.add(  tuple(  [nums[i],nums[j],nums[k]]  )  )

        return [list(i) for i in ans]
        """
        # TWO POINTER APPROACH
        res = []
        nums.sort() # Sort first so we can use two pointers and easily skip duplicate values
        for i, num in enumerate(nums):
            # If the anchor is > 0, no three numbers on right after it can sum to 0 (early exit)
            if num > 0:
                break

            # Skipping duplicate anchor values so you don't generate duplicate triplets
            if i > 0 and num == nums[i - 1]:
                continue
            
            # Set up two pointers for the remaining subarray to the right of i
            l, r = i + 1, len(nums) - 1
            while l<r:
                three_sum = nums[i] + nums[l] + nums[r]
                if three_sum > 0: # reduce the r, to decrease sum.
                    r-=1
                elif three_sum < 0:
                    l+=1
                else: # must be equal =0
                    res.append([nums[i] , nums[l], nums[r]])
                    l+=1
                    r-=1
                    # to skip duplicate values for l after finding a valid triplet, so l doesn't land on the same number twice ,. fast-forwards l over identical elements.
                    while l<r and nums [l] == nums[l-1]:
                        l+=1
            
        return res



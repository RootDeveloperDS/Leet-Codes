class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        l=0
        h=len(nums)-1
        # using the quick sort like logic , of swapping the even and the odd nums to their correct place.
        # two pinters.
        while l<h:
            while l<h and nums[l]%2==0:
                l+=1
            while l<h and nums[h]%2!=0:
                h-=1
            if l<h:
                nums[l],nums[h]=nums[h],nums[l]

        return nums


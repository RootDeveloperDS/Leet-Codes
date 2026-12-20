class Solution:
    def smallestNumber(self, num: int) -> int:
        if num == 0:
            return 0

        nums = list(str(abs(num)))
        nums.sort()  # from small to big
        # print(nums)

        if num < 0:  # a negative number
            ans = "".join(nums[::-1])
            return -int(ans)  # return the biggest negative number.

        # number was +ve, and swap the leading zero to right of first non zero number in nums.
        else:
            for i in range(len(nums)):
                if nums[i] != "0":  # swap 0 with non zero number
                    nums[i], nums[0] = nums[0], nums[i]
                    break

            ans = "".join(nums)
            return int(ans)

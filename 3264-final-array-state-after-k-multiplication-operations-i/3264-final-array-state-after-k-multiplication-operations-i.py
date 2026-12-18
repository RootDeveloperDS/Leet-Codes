class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        for i in range(k):
            # find the min value index and replace iteratively
            # nums [ nums.first_index_of_the_number(minimum_in_the_list)]
            nums[nums.index(min(nums))] = min(nums) * multiplier

        return nums

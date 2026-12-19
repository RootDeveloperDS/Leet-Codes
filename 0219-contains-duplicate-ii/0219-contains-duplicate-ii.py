class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        # Use a dictionary (hash map) to track the last index you saw each number at. As you iterate once through nums, just check if the current value is already in the map and within distance k.
        seen = {}
        for i in range(len(nums)):
            if nums[i] in seen and i - seen[nums[i]] <= k:
                    return True

            seen[nums[i]] = i # { number : index }

        return False



class Solution:
    def canJump(self, nums: list[int]) -> bool:

        farthest = 0
        # this variable tells that , max stone we can somehow anyhow, reach there , from taking any jumps or paths.

        for i in range(len(nums)):
            # if standing srtictly past farthest [where we cannot reach], we are stucked, becsue we cannot reach that stone in any jumps.
            if i > farthest:
                return False

            # for rock i, check the farthest we can reach, i.e. eg, at rock 0, we can jump farthes t possible is 0+i, and so on for each index.
            max_jump_from_now = i + nums[i]  # Rock i + label_distance
            farthest = max(
                farthest, max_jump_from_now
            )  # update the farthest possible is large value.

            # [OPTIONAL] optimissation, if we can reach the farthest now, return TRUE now only , instead of checking next stones.
            if farthest >= len(nums) - 1:
                return True

        return True

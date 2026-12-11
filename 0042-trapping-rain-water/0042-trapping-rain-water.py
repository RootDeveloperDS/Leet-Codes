class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        right= len(height)-1
        total = 0
        # Track the tallest wall from the left and right sides because Water level above any bar is capped by the tallest wall blocking it
        left_max = right_max = 0

        while left<right:
            # Update the highest wall seen so far on both ends.
            # Why: If the current bar is taller than any previous bar on that side, it becomes
            # the new boundary wall (and holds 0 water itself, since left_max - height[left] == 0)
            if height[left] > left_max:
                left_max = height[left]
            if height[right] > right_max:
                right_max = height[right]
            # we can also update the left_max or right_max inside the below conditions using the max(A, B).

            # Compare the current left and right bars and always process the SHORTER side.
            # Why: Water spills over the shorter boundary. Knowing height[right] is taller
            # guarantees there is already a tall enough wall on the right to hold water in,
            # so the water trapped at `left` depends ONLY on `left_max`.
            if height[left] < height [right]:
                # Subtract current bar height from the tallest left wall to get trapped water here. 
                total+= left_max-height[left] # add that diff to total water
                left+=1 # move inward
            else: # right height is small
                total+= right_max - height [right]
                right-=1
            
        return total

            
        
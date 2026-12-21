class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        '''occured = set() # uses O(N) space 
        for i in range(len(nums)):
            if nums[i] in occured:#if already ocured , return
                return nums[i]
            occured.add(nums[i])'''
# T(N) = O(N)
# S(N) = O(N)

    #####################
        # Optimal Floyd’s Tortoise and Hare solution: it runs in O(n) time and O(1) space 
        """
        # Idea: Treat each index as a node and nums[i] as a pointer to the next index.
        # Since values are in [1, n], index 0 is never pointed to (acts as Head).
        # The duplicate value means two indices point to the same node -> cycle entrance.
        """
        # 1: Start one step ahead so the loop doesn't exit at index 0,
        # then advance slow by 1 and fast by 2 until they collide inside the cycle 
        slow = nums[0] # eg. 1
        fast = nums[nums[0]] # [1] => 3
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        
        # when they meet at one point.
        # 2: Reset slow to head (0); moving both by 1 step forces them
        # to meet at the cycle entrance, which is the duplicate number
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        
        return slow

# T(N) = O(N),
# S(N) = O(1)

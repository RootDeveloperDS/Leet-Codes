class Solution:
    def maxDistance(self, nums1: list[int], nums2: list[int]) -> int:
        """# brute force O(N2)
        currdiff = maxdiff = 0
        for j in range(len(nums2)):
            for i in range(len(nums1)):
                if  i <= j and nums1[i] <= nums2[j]:
                    currdiff= j-i
                    maxdiff = max(maxdiff, currdiff)

        return maxdiff"""

        # two pointer
        currdiff = maxdiff = i = j = 0
        n = len(nums1)
        m = len(nums2)
        while i < n and j < m:
            # loop till end. 
            # if valid , calc the max diff
            if nums1[i] <= nums2[j]:
                maxdiff = max(maxdiff, j - i)
                j += 1
            else: # must be invalid , increment the j. 
                i += 1

        return maxdiff

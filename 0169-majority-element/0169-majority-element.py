class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # Boyer–Moore Majority Vote Algorithm
        candidate = None
        count = 0

        for i in nums:
            if (count == 0):  # count 0 means cantidate all vote, was canceled by anothers, so take the current num as our candidate.
                candidate = i
            if i == candidate:  # our candidate gets one more vote +1.
                count += 1
            else:  # else the num is diff from our candidate, reduce the vote by -1.
                count -= 1
            print(candidate, count)

        return candidate

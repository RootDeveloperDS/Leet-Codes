class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # since faster than biggest pile never saves time.
        # do the celinign division, i.e rounds to the nearest int, i.e., currect number(1.2) => x int(2)
        left = 1
        right = max(piles)
        while left < right:
            mid = (left + right) //2
            # find celing ans for every element and sum to get the total hours it would take.
            hours = sum( math.ceil(p/mid) for p in piles)
            #print(hours)
            if hours <= h:  # we are very fast, plz dont hurry; reduce the speed .
                right = mid
            else: # we are too slow speed , and guard will caught us; inc the speed
                left = mid +1

        return left # the slowest approved speed.